"""Minimal Python helper to call your local llama.cpp coding AI from any script or CLI.

Prerequisites:
    Start llama-server with the recommended MoE model:
      $env:GGML_VK_VISIBLE_DEVICES = "-1"
      C:\\Users\\qnhat\\tools\\llama-cpp\\llama-server.exe `
        -m C:\\Users\\qnhat\\models\\Qwen3-Coder-30B-A3B-Instruct-IQ4_XS.gguf `
        -dev none -ngl 0 -t 6 -np 1 -c 4096 --host 127.0.0.1 --port 8080

Usage:
    python ask_local_ai.py "Write a Python function is_palindrome(s: str) -> bool"
    python ask_local_ai.py --file pe_exams/05_SP26_C_312_6397_6542/Q1.py
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import requests


def ask_local_coder(
    prompt: str,
    api_base: str = "http://127.0.0.1:8080",
    model: str = "Qwen3-Coder-30B-A3B-Instruct-IQ4_XS",
    temperature: float = 0.0,
    max_tokens: int = 1536,
) -> tuple[str, dict]:
    """Send a coding prompt to the local OpenAI-compatible server and return (response_text, metrics)."""
    resp = requests.post(
        api_base.rstrip("/") + "/v1/chat/completions",
        json={
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an expert Python/NLP coding assistant. "
                        "Provide clean, bug-free Python 3 solutions with edge-case handling."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
            "repeat_penalty": 1.05,
        },
        timeout=600,
    )
    resp.raise_for_status()
    data = resp.json()
    content = data["choices"][0]["message"].get("content", "")
    timings = data.get("timings", {})
    metrics = {
        "tokens_per_sec": timings.get("predicted_per_second"),
        "predicted_tokens": timings.get("predicted_n"),
    }
    return content, metrics


def extract_python_block(text: str) -> str:
    """Return the last ```python ... ``` block if present, otherwise raw text."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    return blocks[-1].strip() if blocks else text


def main() -> None:
    parser = argparse.ArgumentParser(description="Call local llama-server coding AI from Python.")
    parser.add_argument("prompt", nargs="?", help="Task or coding prompt")
    parser.add_argument("--file", type=Path, help="Optional Python file stub to solve")
    parser.add_argument("--api-base", default="http://127.0.0.1:8080")
    parser.add_argument("--model", default="Qwen3-Coder-30B-A3B-Instruct-IQ4_XS")
    parser.add_argument("--code-only", action="store_true", help="Print only extracted Python code")
    args = parser.parse_args()

    if args.file:
        content = args.file.read_text(encoding="utf-8")
        prompt = f"Solve the following Python problem cleanly:\n\n```python\n{content}\n```"
    elif args.prompt:
        prompt = args.prompt
    else:
        parser.error("Provide either a prompt string or --file <path>")

    reply, metrics = ask_local_coder(prompt, api_base=args.api_base, model=args.model)
    print(extract_python_block(reply) if args.code_only else reply)
    if metrics.get("tokens_per_sec"):
        print(f"\n[Local AI] {metrics['predicted_tokens']} tokens @ {metrics['tokens_per_sec']:.2f} tok/s")


if __name__ == "__main__":
    main()
