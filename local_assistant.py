"""Automated Local AI Terminal Assistant with Context Engineering & Memory Harness.

Designed for laptop CPU inference (Intel Core i5-11320H, 32 GB RAM) using llama.cpp.
Automatically manages the local llama-server lifecycle, captures current workspace/git
context, injects referenced files (@path/to/file), manages sliding-window token memory
with rolling summarization, and streams answers directly in the terminal.

Usage:
    # Interactive REPL in any directory:
    python local_assistant.py

    # One-shot prompt in terminal:
    python local_assistant.py "Explain why regex needs \\b in extract_forum_tags"

    # Attach files and/or switch model preset:
    python local_assistant.py --file pe_exams/06_SP26_D_400_6543/Q3.py "Fix edge cases"
    python local_assistant.py --preset reasoning "Solve this DP problem step by step"
"""

from __future__ import annotations

import argparse
import ast
import atexit
import ctypes
from dataclasses import dataclass, field
from datetime import datetime
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any

import requests

# Ensure UTF-8 terminal output on Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

LLAMA_SERVER_EXE = Path(r"C:\Users\qnhat\tools\llama-cpp\llama-server.exe")
MODELS_DIR = Path(r"C:\Users\qnhat\models")
SESSIONS_DIR = Path.home() / ".local_ai_sessions"

IGNORE_DIRS = {
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "node_modules",
    ".pytest_cache",
    ".mypy_cache",
    "dist",
    "build",
}


@dataclass(frozen=True)
class ModelPreset:
    name: str
    gguf_file: str
    description: str
    ctx_size: int = 8192
    threads: int = 6
    reasoning_budget: int | None = None
    default_max_tokens: int = 2048


MODEL_PRESETS: dict[str, ModelPreset] = {
    "coder": ModelPreset(
        name="Qwen3-Coder-30B-A3B-Instruct-IQ4_XS",
        gguf_file="Qwen3-Coder-30B-A3B-Instruct-IQ4_XS.gguf",
        description="30.5B MoE (3.3B active) — fastest (~9.1 tok/s) & highest accuracy (104/110)",
        ctx_size=8192,
        threads=6,
        default_max_tokens=2048,
    ),
    "reasoning": ModelPreset(
        name="DeepSeek-R1-0528-Qwen3-8B-Q4_K_M",
        gguf_file="DeepSeek-R1-0528-Qwen3-8B-Q4_K_M.gguf",
        description="8.2B Distilled R1 reasoning w/ 512-tok CoT budget (~4.0 tok/s)",
        ctx_size=8192,
        threads=6,
        reasoning_budget=512,
        default_max_tokens=2048,
    ),
    "hybrid": ModelPreset(
        name="Qwen3.5-9B-Q4_K_M",
        gguf_file="Qwen3.5-9B-Q4_K_M.gguf",
        description="9.0B Hybrid thinking+coding w/ 400-tok CoT budget (~3.9 tok/s)",
        ctx_size=8192,
        threads=6,
        reasoning_budget=400,
        default_max_tokens=2048,
    ),
    "fast": ModelPreset(
        name="Qwen2.5-Coder-7B-Instruct-Q4_K_M",
        gguf_file="Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf",
        description="7.6B Dense Coder — lowest RAM (4.36 GiB, ~4.7 tok/s)",
        ctx_size=8192,
        threads=6,
        default_max_tokens=1536,
    ),
}


def get_ram_status_gb() -> tuple[float, float]:
    """Return (free_gb, total_gb) physical RAM instantly via Win32 API."""

    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [
            ("dwLength", ctypes.c_ulong),
            ("dwMemoryLoad", ctypes.c_ulong),
            ("ullTotalPhys", ctypes.c_ulonglong),
            ("ullAvailPhys", ctypes.c_ulonglong),
            ("ullTotalPageFile", ctypes.c_ulonglong),
            ("ullAvailPageFile", ctypes.c_ulonglong),
            ("ullTotalVirtual", ctypes.c_ulonglong),
            ("ullAvailVirtual", ctypes.c_ulonglong),
            ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
        ]

    stat = MEMORYSTATUSEX()
    stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
        gb = 1024**3
        return round(stat.ullAvailPhys / gb, 2), round(stat.ullTotalPhys / gb, 2)
    return 0.0, 0.0


def collect_workspace_context(cwd: Path, max_tree_entries: int = 40) -> str:
    """Build a compact, token-efficient context snapshot of the current directory & git state."""
    lines = [
        f"Working Directory: {cwd}",
        f"Python: {sys.version.split()[0]} ({sys.platform})",
    ]

    # Git metadata if inside a repository
    try:
        top = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=3,
        )
        if top.returncode == 0:
            branch = subprocess.run(
                ["git", "rev-parse", "--abbrev-ref", "HEAD"],
                cwd=str(cwd),
                capture_output=True,
                text=True,
                timeout=3,
            ).stdout.strip()
            status = subprocess.run(
                ["git", "status", "--short"],
                cwd=str(cwd),
                capture_output=True,
                text=True,
                timeout=3,
            ).stdout.strip()
            lines.append(f"Git Repo Root: {top.stdout.strip()} (branch: {branch})")
            if status:
                short_status = "\n".join(status.splitlines()[:10])
                lines.append(f"Git Status (top 10):\n{short_status}")
    except Exception:
        pass

    # Compact directory tree (depth <= 2)
    entries: list[str] = []
    try:
        for item in sorted(cwd.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower())):
            if item.name in IGNORE_DIRS or item.name.startswith("."):
                continue
            if item.is_dir():
                entries.append(f"  {item.name}/")
                try:
                    sub_items = [
                        s for s in sorted(item.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
                        if s.name not in IGNORE_DIRS and not s.name.startswith(".")
                    ]
                    for sub in sub_items[:6]:
                        suffix = "/" if sub.is_dir() else ""
                        entries.append(f"    {sub.name}{suffix}")
                    if len(sub_items) > 6:
                        entries.append(f"    ... (+{len(sub_items) - 6} more)")
                except PermissionError:
                    pass
            else:
                entries.append(f"  {item.name}")
            if len(entries) >= max_tree_entries:
                entries.append("  ... (tree truncated)")
                break
    except PermissionError:
        entries.append("  (permission denied)")

    if entries:
        lines.append("Directory Structure:\n" + "\n".join(entries))
    return "\n".join(lines)


def read_file_for_context(path: Path, max_chars: int = 12000) -> str:
    """Read a file cleanly with line numbers and safe truncation for context injection."""
    resolved = path.resolve()
    text = resolved.read_text(encoding="utf-8", errors="replace")
    truncated = False
    if len(text) > max_chars:
        text = text[:max_chars]
        truncated = True
    numbered = "\n".join(f"{i:4d}: {ln}" for i, ln in enumerate(text.splitlines(), start=1))
    note = "\n... [truncated for context budget]" if truncated else ""
    return f"=== FILE: {path} ({resolved}) ===\n{numbered}{note}\n=== END FILE ==="


class ServerManager:
    """Manages local llama-server.exe process lifecycle and health checks."""

    def __init__(self, port: int = 8080, host: str = "127.0.0.1", keep_server: bool = False) -> None:
        self.host = host
        self.port = port
        self.api_base = f"http://{host}:{port}"
        self.keep_server = keep_server
        self.proc: subprocess.Popen | None = None
        self.owned_server = False
        self.active_preset: str | None = None
        atexit.register(self.stop)

    def is_healthy(self, timeout: float = 1.5) -> bool:
        try:
            r = requests.get(f"{self.api_base}/health", timeout=timeout)
            return r.status_code == 200
        except Exception:
            return False

    def ensure_running(self, preset_key: str, attach_only: bool = False) -> None:
        if attach_only or (self.proc is None and self.is_healthy()):
            if self.is_healthy():
                print(f"[Server] Attached to existing local server at {self.api_base}")
                self.active_preset = preset_key
                return
            if attach_only:
                raise RuntimeError(f"No server reachable at {self.api_base} (--attach specified).")

        if self.active_preset == preset_key and self.is_healthy():
            return

        self.stop(force=True)
        preset = MODEL_PRESETS[preset_key]
        model_path = MODELS_DIR / preset.gguf_file
        if not LLAMA_SERVER_EXE.exists():
            raise FileNotFoundError(f"llama-server.exe not found at {LLAMA_SERVER_EXE}")
        if not model_path.exists():
            raise FileNotFoundError(f"Model GGUF not found at {model_path}")

        free_gb, total_gb = get_ram_status_gb()
        print(
            f"[Server] Starting '{preset.name}' ({preset.description})\n"
            f"         RAM before load: {free_gb:.2f} / {total_gb:.2f} GB free | ctx={preset.ctx_size} | threads={preset.threads}"
        )

        cmd = [
            str(LLAMA_SERVER_EXE),
            "-m",
            str(model_path),
            "-dev",
            "none",
            "-ngl",
            "0",
            "-t",
            str(preset.threads),
            "-np",
            "1",
            "-c",
            str(preset.ctx_size),
            "--host",
            self.host,
            "--port",
            str(self.port),
        ]
        if preset.reasoning_budget is not None:
            cmd.extend(["--reasoning-budget", str(preset.reasoning_budget)])

        env = os.environ.copy()
        env["GGML_VK_VISIBLE_DEVICES"] = "-1"

        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        self.proc = subprocess.Popen(
            cmd,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creation_flags,
        )
        self.owned_server = True
        self.active_preset = preset_key

        t0 = time.perf_counter()
        while time.perf_counter() - t0 < 90:
            if self.proc.poll() is not None:
                raise RuntimeError(f"llama-server exited unexpectedly with code {self.proc.returncode}")
            if self.is_healthy(timeout=1.0):
                dt = time.perf_counter() - t0
                free_after, _ = get_ram_status_gb()
                print(f"[Server] Ready in {dt:.1f}s at {self.api_base} (RAM free: {free_after:.2f} GB)")
                return
            time.sleep(0.5)
        raise TimeoutError("Timed out waiting for llama-server /health to become ready.")

    def stop(self, force: bool = False) -> None:
        if self.proc is not None and self.owned_server and (force or not self.keep_server):
            try:
                self.proc.terminate()
                self.proc.wait(timeout=5)
            except Exception:
                try:
                    self.proc.kill()
                except Exception:
                    pass
            self.proc = None
            self.owned_server = False
            self.active_preset = None


@dataclass
class MemoryManager:
    """Manages short-term conversation turns, pinned files, and rolling memory compression."""

    api_base: str
    ctx_size: int
    pinned_files: dict[str, str] = field(default_factory=dict)
    history: list[dict[str, str]] = field(default_factory=list)
    rolling_summary: str = ""

    def estimate_tokens(self, text: str) -> int:
        try:
            r = requests.post(
                f"{self.api_base}/tokenize",
                json={"content": text},
                timeout=3,
            )
            if r.status_code == 200:
                return len(r.json().get("tokens", []))
        except Exception:
            pass
        return max(1, len(text) // 4)

    def pin_file(self, path: Path) -> str:
        key = str(path)
        self.pinned_files[key] = read_file_for_context(path)
        return key

    def unpin_file(self, target: str) -> bool:
        for k in list(self.pinned_files.keys()):
            if k == target or Path(k).name == target:
                del self.pinned_files[k]
                return True
        return False

    def build_system_prompt(self, workspace_ctx: str) -> str:
        parts = [
            "You are a senior software & NLP engineering assistant running locally on the user's laptop.",
            "Reasoning & Context Harness:",
            "1. Ground every technical claim in the Workspace Context and Attached Files below—never invent unseen files or outputs.",
            "2. Reason carefully about edge cases (empty inputs, whitespace, punctuation, case sensitivity, regex boundaries, types) before giving your final answer or code.",
            "3. Respond directly and concisely in the terminal. Use the user's language (Vietnamese or English) as appropriate.",
            "4. When providing Python code, include required imports and clean, runnable logic.",
            "",
            "--- WORKSPACE CONTEXT ---",
            workspace_ctx,
        ]
        if self.pinned_files:
            parts.append("\n--- PINNED FILES IN WORKING MEMORY ---")
            parts.extend(self.pinned_files.values())
        if self.rolling_summary:
            parts.append("\n--- EARLIER CONVERSATION MEMORY SUMMARY ---")
            parts.append(self.rolling_summary)
        return "\n".join(parts)

    def trim_if_needed(self, system_prompt: str, max_response_tokens: int) -> int:
        """Keep total prompt tokens safely under 75% of ctx_size via rolling summarization."""
        budget = int(self.ctx_size * 0.75) - max_response_tokens
        budget = max(1024, budget)

        def total_used() -> int:
            joined = system_prompt + "\n" + "\n".join(m["content"] for m in self.history)
            return self.estimate_tokens(joined)

        used = total_used()
        while used > budget and len(self.history) >= 4:
            # Pop oldest user+assistant pair into rolling summary
            u_msg = self.history.pop(0)
            a_msg = self.history.pop(0) if self.history else {"content": ""}
            snippet = (
                f"- User asked: {u_msg['content'][:200].replace(chr(10), ' ')}\n"
                f"  Assistant answered: {a_msg['content'][:260].replace(chr(10), ' ')}"
            )
            self.rolling_summary = (self.rolling_summary + "\n" + snippet).strip()[-2500:]
            used = total_used()
        return used

    def save_session(self, name: str) -> Path:
        SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name)
        path = SESSIONS_DIR / f"{safe}.json"
        payload = {
            "saved_at": datetime.now().isoformat(timespec="seconds"),
            "rolling_summary": self.rolling_summary,
            "pinned_files": self.pinned_files,
            "history": self.history,
        }
        path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        return path

    def load_session(self, name: str) -> Path:
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name)
        path = SESSIONS_DIR / f"{safe}.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        self.rolling_summary = payload.get("rolling_summary", "")
        self.pinned_files = payload.get("pinned_files", {})
        self.history = payload.get("history", [])
        return path


def resolve_at_file_mentions(prompt: str, cwd: Path) -> tuple[str, list[str]]:
    """Find @path/to/file tokens in prompt, read existing files, and attach them inline."""
    attached_blocks: list[str] = []
    attached_names: list[str] = []
    for token in re.findall(r"@([A-Za-z0-9_./\\:-]+)", prompt):
        candidate = (cwd / token) if not Path(token).is_absolute() else Path(token)
        if candidate.is_file():
            attached_blocks.append(read_file_for_context(candidate))
            attached_names.append(token)
    if not attached_blocks:
        return prompt, []
    enriched = prompt + "\n\n--- REFERENCED FILES ---\n" + "\n".join(attached_blocks)
    return enriched, attached_names


def extract_last_python_block(text: str) -> str | None:
    cleaned = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", cleaned, flags=re.DOTALL | re.IGNORECASE)
    return blocks[-1].strip() if blocks else None


def check_python_syntax(code: str) -> str | None:
    try:
        ast.parse(code)
        return None
    except SyntaxError as exc:
        return f"SyntaxError at line {exc.lineno}: {exc.msg}"


def stream_chat_completion(
    api_base: str,
    model_name: str,
    messages: list[dict[str, str]],
    temperature: float,
    max_tokens: int,
) -> tuple[str, dict[str, Any]]:
    """Stream chat completion tokens to terminal in real time and return (full_content, metrics)."""
    url = f"{api_base}/v1/chat/completions"
    payload = {
        "model": model_name,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "repeat_penalty": 1.05,
        "stream": True,
        "stream_options": {"include_usage": True},
    }
    t0 = time.perf_counter()
    chunks: list[str] = []
    reasoning_chunks: list[str] = []
    in_reasoning_field = False
    usage: dict[str, Any] = {}
    timings: dict[str, Any] = {}

    with requests.post(url, json=payload, stream=True, timeout=900) as resp:
        resp.raise_for_status()
        resp.encoding = "utf-8"
        for raw_bytes in resp.iter_lines(decode_unicode=False):
            if not raw_bytes:
                continue
            raw_line = raw_bytes.decode("utf-8", errors="replace")
            if not raw_line.startswith("data: "):
                continue
            data_str = raw_line[6:].strip()
            if data_str == "[DONE]":
                break
            try:
                evt = json.loads(data_str)
            except json.JSONDecodeError:
                continue

            if "usage" in evt and evt["usage"]:
                usage = evt["usage"]
            if "timings" in evt and evt["timings"]:
                timings = evt["timings"]

            choices = evt.get("choices") or []
            if not choices:
                continue
            delta = choices[0].get("delta") or {}

            r_tok = delta.get("reasoning_content")
            if r_tok:
                if not in_reasoning_field:
                    in_reasoning_field = True
                    print("\n[Thinking]\n", end="", flush=True)
                print(r_tok, end="", flush=True)
                reasoning_chunks.append(r_tok)

            c_tok = delta.get("content")
            if c_tok:
                if in_reasoning_field:
                    in_reasoning_field = False
                    print("\n\n[Answer]\n", end="", flush=True)
                print(c_tok, end="", flush=True)
                chunks.append(c_tok)

    print("", flush=True)
    elapsed = time.perf_counter() - t0
    full_answer = "".join(chunks)
    comp_tokens = usage.get("completion_tokens") or timings.get("predicted_n") or max(1, len(full_answer) // 4)
    tps = timings.get("predicted_per_second") or (comp_tokens / elapsed if elapsed > 0 else 0.0)
    return full_answer, {
        "elapsed_sec": round(elapsed, 2),
        "completion_tokens": comp_tokens,
        "tokens_per_sec": round(tps, 2),
        "prompt_tokens": usage.get("prompt_tokens") or timings.get("prompt_n") or 0,
    }


def run_turn(
    user_input: str,
    cwd: Path,
    server: ServerManager,
    memory: MemoryManager,
    preset: ModelPreset,
    temperature: float,
    auto_verify: bool,
) -> str:
    enriched_prompt, mentioned = resolve_at_file_mentions(user_input, cwd)
    if mentioned:
        print(f"[Context] Attached: {', '.join(mentioned)}")

    workspace_ctx = collect_workspace_context(cwd)
    sys_prompt = memory.build_system_prompt(workspace_ctx)
    prompt_tok_est = memory.trim_if_needed(sys_prompt, preset.default_max_tokens)

    messages = [{"role": "system", "content": sys_prompt}]
    messages.extend(memory.history)
    messages.append({"role": "user", "content": enriched_prompt})

    print(f"\n--- {preset.name} ---")
    answer, metrics = stream_chat_completion(
        api_base=server.api_base,
        model_name=preset.name,
        messages=messages,
        temperature=temperature,
        max_tokens=preset.default_max_tokens,
    )

    # Optional automatic Python syntax verification + 1-step self-repair in terminal
    py_code = extract_last_python_block(answer)
    syntax_note = ""
    if py_code:
        err = check_python_syntax(py_code)
        if err and auto_verify:
            print(f"\n[Harness] {err} -> Running 1 self-repair pass...")
            repair_msgs = messages + [
                {"role": "assistant", "content": answer},
                {"role": "user", "content": f"The Python code has a {err}. Fix it and output the corrected response."},
            ]
            answer, metrics = stream_chat_completion(
                api_base=server.api_base,
                model_name=preset.name,
                messages=repair_msgs,
                temperature=0.0,
                max_tokens=preset.default_max_tokens,
            )
            py_code = extract_last_python_block(answer)
            err = check_python_syntax(py_code) if py_code else None
        syntax_note = " | Python syntax: OK" if not err else f" | {err}"

    # Update short-term conversation memory (store concise prompt to avoid re-bloat)
    memory.history.append({"role": "user", "content": user_input})
    memory.history.append({"role": "assistant", "content": answer})

    free_gb, total_gb = get_ram_status_gb()
    used_tok = metrics["prompt_tokens"] or prompt_tok_est
    ctx_pct = round(100 * (used_tok + metrics["completion_tokens"]) / preset.ctx_size, 1)
    print(
        f"[{preset.name} | {metrics['tokens_per_sec']} tok/s | {metrics['completion_tokens']} tok "
        f"| {metrics['elapsed_sec']}s | ctx {ctx_pct}% ({preset.ctx_size}) | RAM free {free_gb}/{total_gb} GB{syntax_note}]\n"
    )
    return answer


def print_help() -> None:
    print(
        """
Commands:
  @<path>              Attach a file inline inside any prompt (e.g. "Explain @Q3.py")
  /pin <path>          Pin a file in persistent working memory across turns
  /unpin <path>        Remove a pinned file
  /files               List currently pinned files
  /context             Show workspace context, memory summary, and RAM/token stats
  /model <preset>      Switch model preset: coder | reasoning | hybrid | fast
  /run                 Execute the last Python code block from the previous answer
  /clear               Clear conversation history & rolling memory
  /save [name]         Save session memory to ~/.local_ai_sessions/
  /load <name>         Load saved session memory
  /help                Show this help
  /exit                Quit (stops managed llama-server automatically)
""".strip()
    )


def interactive_repl(
    cwd: Path,
    server: ServerManager,
    memory: MemoryManager,
    preset_key: str,
    temperature: float,
    auto_verify: bool,
) -> None:
    preset = MODEL_PRESETS[preset_key]
    print("=" * 72)
    print(f"Local AI Terminal Assistant | Preset: {preset_key} ({preset.name})")
    print(f"Workspace: {cwd}")
    print("Tip: Type your prompt directly, use @file.py to include files, or /help for commands.")
    print("=" * 72)

    last_answer = ""
    while True:
        try:
            user_input = input("You > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            break

        if not user_input:
            continue

        if user_input.startswith("/"):
            parts = user_input.split(maxsplit=1)
            cmd = parts[0].lower()
            arg = parts[1].strip() if len(parts) > 1 else ""

            if cmd in {"/exit", "/quit", "/q"}:
                break
            elif cmd == "/help":
                print_help()
            elif cmd == "/clear":
                memory.history.clear()
                memory.rolling_summary = ""
                print("[Memory] Cleared conversation history and summary.")
            elif cmd == "/files":
                print("Pinned files:", list(memory.pinned_files.keys()) or "(none)")
            elif cmd == "/pin":
                p = (cwd / arg) if not Path(arg).is_absolute() else Path(arg)
                if p.is_file():
                    key = memory.pin_file(p)
                    print(f"[Memory] Pinned: {key}")
                else:
                    print(f"[Error] File not found: {arg}")
            elif cmd == "/unpin":
                print("[Memory] Unpinned." if memory.unpin_file(arg) else f"[Error] Not pinned: {arg}")
            elif cmd == "/context":
                ws = collect_workspace_context(cwd)
                sys_p = memory.build_system_prompt(ws)
                tok = memory.estimate_tokens(sys_p + "\n".join(m["content"] for m in memory.history))
                free_gb, total_gb = get_ram_status_gb()
                print(
                    f"\n--- CONTEXT & MEMORY ---\n{ws}\n"
                    f"Pinned files: {list(memory.pinned_files.keys())}\n"
                    f"History turns: {len(memory.history) // 2} | Rolling summary chars: {len(memory.rolling_summary)}\n"
                    f"Estimated context tokens: ~{tok} / {preset.ctx_size} | RAM free: {free_gb}/{total_gb} GB\n"
                )
            elif cmd == "/model":
                if arg not in MODEL_PRESETS:
                    print("Available presets:", ", ".join(f"{k} ({v.description})" for k, v in MODEL_PRESETS.items()))
                    continue
                preset_key = arg
                preset = MODEL_PRESETS[preset_key]
                server.ensure_running(preset_key)
                memory.api_base = server.api_base
                memory.ctx_size = preset.ctx_size
            elif cmd == "/run":
                code = extract_last_python_block(last_answer)
                if not code:
                    print("[Run] No Python code block found in the last response.")
                    continue
                print("\n--- Executing Python code ---")
                proc = subprocess.run([sys.executable, "-c", code], cwd=str(cwd), text=True)
                print(f"--- Exit code: {proc.returncode} ---\n")
            elif cmd == "/save":
                name = arg or datetime.now().strftime("session_%Y%m%d_%H%M%S")
                path = memory.save_session(name)
                print(f"[Memory] Saved to {path}")
            elif cmd == "/load":
                if not arg:
                    saved = sorted(SESSIONS_DIR.glob("*.json")) if SESSIONS_DIR.exists() else []
                    print("Saved sessions:", [s.stem for s in saved] or "(none)")
                else:
                    try:
                        path = memory.load_session(arg)
                        print(f"[Memory] Loaded {path} ({len(memory.history) // 2} turns)")
                    except FileNotFoundError:
                        print(f"[Error] Session not found: {arg}")
            else:
                print(f"Unknown command '{cmd}'. Type /help.")
            continue

        last_answer = run_turn(user_input, cwd, server, memory, preset, temperature, auto_verify)


def main() -> None:
    parser = argparse.ArgumentParser(description="Automated Local AI Terminal Assistant")
    parser.add_argument("prompt", nargs="*", help="Optional one-shot prompt (omit for interactive REPL)")
    parser.add_argument(
        "--preset",
        choices=list(MODEL_PRESETS.keys()),
        default="coder",
        help="Model preset (default: coder = Qwen3-Coder-30B-A3B)",
    )
    parser.add_argument("--file", "-f", action="append", default=[], help="Pin file(s) into context")
    parser.add_argument("--port", type=int, default=8080, help="Local llama-server port (default: 8080)")
    parser.add_argument("--attach", action="store_true", help="Attach to an already-running server")
    parser.add_argument("--keep-server", action="store_true", help="Leave llama-server running on exit")
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--no-verify", action="store_true", help="Disable automatic Python syntax repair")
    args = parser.parse_args()

    cwd = Path.cwd()
    preset_key = args.preset
    preset = MODEL_PRESETS[preset_key]

    server = ServerManager(port=args.port, keep_server=args.keep_server)
    server.ensure_running(preset_key, attach_only=args.attach)

    memory = MemoryManager(api_base=server.api_base, ctx_size=preset.ctx_size)
    for f_arg in args.file:
        p = (cwd / f_arg) if not Path(f_arg).is_absolute() else Path(f_arg)
        if not p.is_file():
            raise FileNotFoundError(f"Context file not found: {f_arg}")
        memory.pin_file(p)

    try:
        if args.prompt:
            prompt_text = " ".join(args.prompt)
            run_turn(prompt_text, cwd, server, memory, preset, args.temperature, not args.no_verify)
        elif not sys.stdin.isatty():
            piped = sys.stdin.read().strip()
            if piped:
                run_turn(piped, cwd, server, memory, preset, args.temperature, not args.no_verify)
        else:
            interactive_repl(cwd, server, memory, preset_key, args.temperature, not args.no_verify)
    finally:
        server.stop()


if __name__ == "__main__":
    main()
