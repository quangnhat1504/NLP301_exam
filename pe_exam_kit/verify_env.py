"""
NLP301c PE - Pure Python Stdlib Environment Verifier
====================================================
Kiem tra moi truong thi theo Noi quy Phong Khao Thi FPTU Da Nang:
  1. Python >= 3.8
  2. Cac module thu vien chuan quan trong (`re`, `string`, `collections`, `math`, `itertools`, `json`, `pathlib`, `ast`, `zipfile`)
  3. Ho tro UTF-8 & thu muc template an danh `PE_SUBMISSION_TEMPLATE`
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path


REQUIRED_STDLIB_MODULES = [
    "re",
    "string",
    "collections",
    "math",
    "itertools",
    "functools",
    "json",
    "os",
    "pathlib",
    "ast",
    "zipfile",
]


def main() -> int:
    print("=== NLP301c PE ENVIRONMENT CHECK (100% STDLIB) ===")
    print(f"Python executable : {sys.executable}")
    print(f"Python version    : {sys.version.split()[0]}")
    if sys.version_info < (3, 8):
        print("[FAIL] Python must be >= 3.8")
        return 1

    missing = []
    for mod in REQUIRED_STDLIB_MODULES:
        try:
            importlib.import_module(mod)
        except Exception as exc:
            missing.append((mod, str(exc)))

    if missing:
        print(f"[FAIL] Missing stdlib modules: {missing}")
        return 1
    print("[PASS] All core Python Standard Library modules available!")

    # Smoke test pure stdlib operations
    import re
    from collections import Counter

    assert re.findall(r"\w+|[^\w\s]+", "can't.") == ["can", "'", "t", "."]
    assert Counter(["a", "a", "b"]).most_common(1)[0] == ("a", 2)
    assert "Tiếng Việt UTF-8".encode("utf-8").decode("utf-8") == "Tiếng Việt UTF-8"
    print("[PASS] Stdlib regex, Counter & UTF-8 smoke tests OK!")

    root_dir = Path(__file__).resolve().parent.parent
    template_dir = root_dir / "PE_SUBMISSION_TEMPLATE"
    if not template_dir.is_dir():
        print(f"[FAIL] Missing anonymous template folder: {template_dir}")
        return 1
    print(f"[PASS] Anonymous template folder ready: {template_dir}")

    print("\n>>> ENVIRONMENT READY FOR NLP301c PE (100% STDLIB)! <<<")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
