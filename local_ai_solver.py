"""Local AI Solver & Benchmark Harness for NLP301 PE Exams (11 exams, 44 tasks).

Connects to any OpenAI-compatible local LLM server (llama.cpp `llama-server` or Ollama),
extracts ONLY problem specifications + function signatures (never leaking existing
reference implementations), generates Python solutions, runs `test_exam.py`, and records
accuracy + latency + tokens/sec benchmarks.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

import requests

REPO_ROOT = Path(__file__).resolve().parent
PE_EXAMS_DIR = REPO_ROOT / "pe_exams"

SYSTEM_PROMPT = """You are an expert Python and NLP programmer solving NLP301 practical exam tasks.
Rules:
1. Return ONLY valid Python 3 code inside a single ```python ... ``` code block (no extra prose outside the code block, unless using <think>...</think> before it).
2. Implement the exact function name and signature given in the prompt.
3. Include all required imports at the top (e.g., re, string, collections, nltk, spacy) so the file runs standalone.
4. Read the problem statement, rules, and examples carefully; handle whitespace, case sensitivity, punctuation, and empty-input edge cases accurately.
5. Do NOT hardcode test inputs; write general, clean logic.
6. If using spaCy, load `en_core_web_sm`. If using NLTK `WordPunctTokenizer` or `FreqDist`, import from `nltk` / `nltk.tokenize` / `nltk.probability`."""


def read_clean_source(exam_dir: Path, q_name: str) -> str:
    """Read starter Q*.py from git 'main' if available so benchmarks always see clean specs."""
    rel_path = f"pe_exams/{exam_dir.name}/{q_name}.py"
    try:
        proc = subprocess.run(
            ["git", "show", f"main:{rel_path}"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=10,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout
    except Exception:
        pass
    return (exam_dir / f"{q_name}.py").read_text(encoding="utf-8")


def extract_problem_spec(exam_dir: Path, q_name: str) -> dict[str, str]:
    """Extract problem docstring, signature, and __main__ sample without leaking solution body."""
    q_path = exam_dir / f"{q_name}.py"
    src = read_clean_source(exam_dir, q_name)
    tree = ast.parse(src)
    docstring = ast.get_docstring(tree) or ""

    func_node = next((n for n in tree.body if isinstance(n, ast.FunctionDef)), None)
    if func_node is None:
        raise ValueError(f"No top-level function found in {q_path}")

    lines = src.splitlines()
    # Grab def line(s) up to the colon
    sig_lines = []
    for idx in range(func_node.lineno - 1, len(lines)):
        sig_lines.append(lines[idx])
        if lines[idx].rstrip().endswith(":"):
            break
    signature = "\n".join(sig_lines)

    # Grab __main__ sample if present
    main_idx = src.find('if __name__ == "__main__":')
    main_block = src[main_idx:].strip() if main_idx != -1 else ""

    # Grab README section for this question if present
    readme_text = ""
    readme_path = exam_dir / "README.md"
    if readme_path.exists():
        rm = readme_path.read_text(encoding="utf-8")
        pattern = rf"(## {q_name}\b.*?)(?=\n## Q\d|\Z)"
        m = re.search(pattern, rm, flags=re.DOTALL)
        if m:
            readme_text = m.group(1).strip()

    stub = (
        f'r"""\n{docstring}\n"""\n\n\n'
        f"{signature}\n"
        f"    pass\n\n\n"
        f"{main_block}\n"
    )
    return {
        "exam": exam_dir.name,
        "question": q_name,
        "func_name": func_node.name,
        "docstring": docstring,
        "signature": signature,
        "readme_section": readme_text,
        "main_block": main_block,
        "stub": stub,
    }


def strip_thinking_and_extract_code(raw_text: str) -> tuple[str, str]:
    """Separate <think>...</think> reasoning from the generated Python code."""
    thinking = ""
    think_match = re.search(r"<think>(.*?)</think>", raw_text, flags=re.DOTALL)
    if think_match:
        thinking = think_match.group(1).strip()
        cleaned = raw_text[think_match.end():].strip()
    else:
        # Handle unclosed <think> if model hit token limit while thinking
        if "<think>" in raw_text and "</think>" not in raw_text:
            return raw_text, ""
        cleaned = raw_text.strip()

    # Extract ```python ... ``` or ``` ... ```
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if blocks:
        code = blocks[-1].strip()
    else:
        code = cleaned
    return thinking, code + "\n"


def call_local_llm(
    api_base: str,
    model: str,
    messages: list[dict[str, str]],
    temperature: float = 0.0,
    max_tokens: int = 1536,
    timeout: int = 1200,
) -> dict[str, Any]:
    """Call OpenAI-compatible local server (/v1/chat/completions) and collect timing metrics."""
    url = api_base.rstrip("/") + "/v1/chat/completions"
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "repeat_penalty": 1.05,
    }
    t0 = time.perf_counter()
    for _ in range(30):
        resp = requests.post(url, json=payload, timeout=timeout)
        if resp.status_code == 503:
            time.sleep(2)
            continue
        break
    elapsed = time.perf_counter() - t0
    resp.raise_for_status()
    data = resp.json()

    msg = data["choices"][0]["message"]
    content = msg.get("content") or ""
    reasoning_field = msg.get("reasoning_content") or ""
    if reasoning_field and "<think>" not in content:
        full_raw = f"<think>\n{reasoning_field}\n</think>\n{content}"
    else:
        full_raw = content

    usage = data.get("usage", {})
    timings = data.get("timings", {})
    pred_tps = timings.get("predicted_per_second")
    prompt_tps = timings.get("prompt_per_second")
    completion_tokens = usage.get("completion_tokens") or timings.get("predicted_n") or 0
    prompt_tokens = usage.get("prompt_tokens") or timings.get("prompt_n") or 0
    if pred_tps is None and elapsed > 0 and completion_tokens:
        pred_tps = round(completion_tokens / elapsed, 2)

    thinking, code = strip_thinking_and_extract_code(full_raw)
    return {
        "raw": full_raw,
        "thinking": thinking,
        "code": code,
        "elapsed_sec": round(elapsed, 2),
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "tokens_per_sec": round(pred_tps, 2) if pred_tps else None,
        "prompt_tokens_per_sec": round(prompt_tps, 2) if prompt_tps else None,
    }


def run_sample_main(exam_dir: Path, q_name: str, main_block: str) -> str:
    """Run the starter __main__ sample against the generated file to capture actual output/errors."""
    q_path = exam_dir / f"{q_name}.py"
    code = q_path.read_text(encoding="utf-8")
    if 'if __name__ == "__main__":' not in code and main_block:
        test_code = code.rstrip() + "\n\n\n" + main_block + "\n"
        cmd = [sys.executable, "-c", test_code]
    else:
        cmd = [sys.executable, str(q_path)]
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(exam_dir),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
        )
        out = (proc.stdout or "").strip()
        err = (proc.stderr or "").strip()
        parts = []
        if out:
            parts.append(f"stdout: {out[:400]}")
        if err:
            parts.append(f"stderr: {err[:400]}")
        return "\n".join(parts) if parts else "(no output)"
    except Exception as exc:
        return f"(sample execution failed: {exc})"


def run_exam_grader(exam_dir: Path) -> tuple[int, int, dict[str, tuple[bool, str]], str]:
    """Run test_exam.py in exam_dir and parse per-question pass/fail + total score."""
    proc = subprocess.run(
        [sys.executable, "test_exam.py"],
        cwd=str(exam_dir),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
    )
    output = proc.stdout + ("\n" + proc.stderr if proc.stderr else "")
    q_results: dict[str, tuple[bool, str]] = {}
    for line in output.splitlines():
        m_pass = re.match(r"\[PASS\]\s+(Q\d)\s+\(\+(\d+)\s+marks?\):\s*(.*)", line)
        if m_pass:
            q_results[m_pass.group(1)] = (True, line)
        m_fail = re.match(r"\[FAIL\]\s+(Q\d)\s+\(0/(\d+)\s+marks?\):\s*(.*)", line)
        if m_fail:
            q_results[m_fail.group(1)] = (False, line)

    score_match = re.search(r"TỔNG ĐIỂM:\s*(\d+)\s*/\s*(\d+)", output)
    score = int(score_match.group(1)) if score_match else 0
    max_score = int(score_match.group(2)) if score_match else 10
    return score, max_score, q_results, output


def build_prompt(spec: dict[str, str], no_think: bool = False) -> str:
    """Build user prompt for a single exam question."""
    prefix = "/no_think\n" if no_think else ""
    return (
        f"{prefix}Solve the following NLP301 exam problem ({spec['exam']} - {spec['question']}).\n\n"
        f"Specification from README:\n{spec['readme_section']}\n\n"
        f"Starter file (`{spec['question']}.py`):\n```python\n{spec['stub']}```\n\n"
        f"Write the complete `{spec['question']}.py` file implementing `{spec['func_name']}` accurately."
    )


def solve_and_evaluate(
    api_base: str,
    model: str,
    exam_filters: list[str] | None,
    mode: str,
    max_retries: int,
    max_tokens: int,
    apply_to_repo: bool,
    no_think: bool,
    report_path: Path | None,
) -> dict[str, Any]:
    """Solve selected exams with the local model and evaluate via test_exam.py."""
    all_exams = sorted(p for p in PE_EXAMS_DIR.iterdir() if p.is_dir())
    if exam_filters:
        selected = [e for e in all_exams if any(e.name.startswith(f) or f in e.name for f in exam_filters)]
    else:
        selected = all_exams

    if not selected:
        raise ValueError("No matching exams found.")

    work_ctx = None
    if apply_to_repo:
        target_root = PE_EXAMS_DIR
    else:
        work_ctx = tempfile.TemporaryDirectory(prefix="nlp301_bench_")
        target_root = Path(work_ctx.name) / "pe_exams"
        shutil.copytree(PE_EXAMS_DIR, target_root)

    try:
        # Step 1: Extract specs from clean repo (NEVER leaking 01-04 solutions),
        # and reset all Q*.py in target_root to stubs before running!
        exam_specs: dict[str, dict[str, dict[str, str]]] = {}
        for exam_dir in selected:
            target_exam = target_root / exam_dir.name
            exam_specs[exam_dir.name] = {}
            for q_name in ("Q1", "Q2", "Q3", "Q4"):
                spec = extract_problem_spec(exam_dir, q_name)
                exam_specs[exam_dir.name][q_name] = spec
                (target_exam / f"{q_name}.py").write_text(spec["stub"], encoding="utf-8")

        results: list[dict[str, Any]] = []
        total_score = 0
        total_possible = 0
        zero_shot_total = 0
        all_tps: list[float] = []
        total_time = 0.0

        for exam_dir in selected:
            target_exam = target_root / exam_dir.name
            print(f"\n=== [{model}] Solving {exam_dir.name} ({mode}) ===", flush=True)
            q_metrics: dict[str, Any] = {}

            for q_name in ("Q1", "Q2", "Q3", "Q4"):
                spec = exam_specs[exam_dir.name][q_name]
                messages = [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": build_prompt(spec, no_think=no_think)},
                ]
                res = call_local_llm(
                    api_base=api_base,
                    model=model,
                    messages=messages,
                    temperature=0.0,
                    max_tokens=max_tokens,
                )
                code = res["code"]
                if not code.strip():
                    code = spec["stub"]
                (target_exam / f"{q_name}.py").write_text(code, encoding="utf-8")
                total_time += res["elapsed_sec"]
                if res["tokens_per_sec"]:
                    all_tps.append(res["tokens_per_sec"])

                q_metrics[q_name] = {
                    "attempts": 1,
                    "elapsed_sec": res["elapsed_sec"],
                    "tokens_per_sec": res["tokens_per_sec"],
                    "prompt_tokens": res["prompt_tokens"],
                    "completion_tokens": res["completion_tokens"],
                    "had_thinking": bool(res["thinking"]),
                    "code": code,
                }
                print(
                    f"  {q_name} ({spec['func_name']}): {res['elapsed_sec']}s, "
                    f"{res['completion_tokens']} tok ({res['tokens_per_sec']} tok/s)",
                    flush=True,
                )

            score, max_score, q_results, grader_out = run_exam_grader(target_exam)
            zero_shot_score = score
            zero_shot_total += zero_shot_score
            print(f"  -> Zero-shot score: {zero_shot_score}/{max_score}", flush=True)

            # Optional agentic self-repair loop on failed questions
            if mode == "repair" and score < max_score:
                for retry in range(1, max_retries + 1):
                    failed_qs = [q for q in ("Q1", "Q2", "Q3", "Q4") if not q_results.get(q, (False, ""))[0]]
                    if not failed_qs:
                        break
                    print(f"  -> Repair pass {retry} for {failed_qs}...", flush=True)
                    for q_name in failed_qs:
                        spec = exam_specs[exam_dir.name][q_name]
                        prev_code = (target_exam / f"{q_name}.py").read_text(encoding="utf-8")
                        err_line = q_results.get(q_name, (False, "Failed assertion"))[1]
                        sample_out = run_sample_main(target_exam, q_name, spec["main_block"])
                        repair_messages = [
                            {"role": "system", "content": SYSTEM_PROMPT},
                            {"role": "user", "content": build_prompt(spec, no_think=no_think)},
                            {"role": "assistant", "content": f"```python\n{prev_code}\n```"},
                            {
                                "role": "user",
                                "content": (
                                    f"Your implementation for `{q_name}.py` failed the automated grader.\n"
                                    f"Grader line: {err_line}\n"
                                    f"Actual output when running starter __main__ sample:\n{sample_out}\n\n"
                                    f"Compare your sample output carefully against the expected Example in the specification! "
                                    f"Check edge cases (case-insensitive sorting like key=str.lower, regex boundaries, punctuation stripping, "
                                    f"empty strings, order preservation, NLTK/spaCy usage) and return the corrected full `{q_name}.py` code."
                                ),
                            },
                        ]
                        res = call_local_llm(
                            api_base=api_base,
                            model=model,
                            messages=repair_messages,
                            temperature=0.1,
                            max_tokens=max_tokens,
                        )
                        if res["code"].strip():
                            (target_exam / f"{q_name}.py").write_text(res["code"], encoding="utf-8")
                            q_metrics[q_name]["code"] = res["code"]
                        total_time += res["elapsed_sec"]
                        if res["tokens_per_sec"]:
                            all_tps.append(res["tokens_per_sec"])
                        q_metrics[q_name]["attempts"] += 1
                        q_metrics[q_name]["elapsed_sec"] = round(
                            q_metrics[q_name]["elapsed_sec"] + res["elapsed_sec"], 2
                        )
                    score, max_score, q_results, grader_out = run_exam_grader(target_exam)
                    print(f"  -> Score after repair {retry}: {score}/{max_score}", flush=True)

            total_score += score
            total_possible += max_score
            for q_name in ("Q1", "Q2", "Q3", "Q4"):
                passed, detail = q_results.get(q_name, (False, "Not reported"))
                q_metrics[q_name]["passed"] = passed
                q_metrics[q_name]["detail"] = detail

            results.append(
                {
                    "exam": exam_dir.name,
                    "zero_shot_score": zero_shot_score,
                    "final_score": score,
                    "max_score": max_score,
                    "questions": q_metrics,
                }
            )
            if report_path:
                report_path.parent.mkdir(parents=True, exist_ok=True)
                partial = {
                    "model": model,
                    "mode": mode,
                    "no_think": no_think,
                    "exams_count": len(results),
                    "zero_shot_total": zero_shot_total,
                    "final_total": total_score,
                    "total_possible": total_possible,
                    "avg_tokens_per_sec": round(sum(all_tps) / len(all_tps), 2) if all_tps else None,
                    "total_inference_sec": round(total_time, 2),
                    "exams": results,
                }
                report_path.write_text(json.dumps(partial, indent=2, ensure_ascii=False), encoding="utf-8")

        summary = {
            "model": model,
            "mode": mode,
            "no_think": no_think,
            "exams_count": len(selected),
            "zero_shot_total": zero_shot_total,
            "final_total": total_score,
            "total_possible": total_possible,
            "avg_tokens_per_sec": round(sum(all_tps) / len(all_tps), 2) if all_tps else None,
            "total_inference_sec": round(total_time, 2),
            "exams": results,
        }
        print(
            f"\n=== SUMMARY [{model}] ===\n"
            f"Zero-shot: {zero_shot_total}/{total_possible} | "
            f"Final: {total_score}/{total_possible} | "
            f"Avg speed: {summary['avg_tokens_per_sec']} tok/s | "
            f"Total time: {summary['total_inference_sec']}s",
            flush=True,
        )
        if report_path:
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        return summary
    finally:
        if work_ctx is not None:
            work_ctx.cleanup()


def main() -> None:
    parser = argparse.ArgumentParser(description="Solve and benchmark NLP301 exams with a local LLM.")
    parser.add_argument("--api-base", default="http://127.0.0.1:8080", help="OpenAI-compatible local endpoint")
    parser.add_argument("--model", required=True, help="Model name/tag for reporting and API payload")
    parser.add_argument("--exams", nargs="*", help="Exam prefixes to run (e.g. 01 05 08). Default: all 11.")
    parser.add_argument("--mode", choices=["zero-shot", "repair"], default="repair")
    parser.add_argument("--max-retries", type=int, default=2)
    parser.add_argument("--max-tokens", type=int, default=2048)
    parser.add_argument("--no-think", action="store_true", help="Prepend /no_think for Qwen3 hybrid models")
    parser.add_argument("--apply", action="store_true", help="Write generated solutions into pe_exams/")
    parser.add_argument("--report", type=Path, help="Path to write JSON benchmark report")
    args = parser.parse_args()

    solve_and_evaluate(
        api_base=args.api_base,
        model=args.model,
        exam_filters=args.exams,
        mode=args.mode,
        max_retries=args.max_retries,
        max_tokens=args.max_tokens,
        apply_to_repo=args.apply,
        no_think=args.no_think,
        report_path=args.report,
    )


if __name__ == "__main__":
    main()
