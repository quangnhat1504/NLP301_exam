"""
NLP301c PE - Submission Validator, Zipper & Template Reset Tool
=================================================================
Cap nhat theo Noi quy Phong Khao Thi FPTU Da Nang (Coursera PE):
  1. KHONG dung ten hoac MSSV khi dat ten file / folder (tru khi de yeu cau).
  2. Moi cau 1 file rieng: Q1.py, Q2.py, Q3.py, Q4.py trong cung 1 folder nop bai.
  3. CHI duoc dung thu vien chuan Python (re, string, math, collections, itertools...).
     KHONG duoc dung NLTK, NumPy, pandas, scikit-learn, spaCy hay bat ky goi pip nao!

Cach dung:
  1. Kiem tra folder mac dinh (PE_SUBMISSION_TEMPLATE) hoac folder theo de bai:
       python pe_exam_kit/check_and_zip.py --folder <TEN_FOLDER_DE_YEU_CAU>
  2. Kiem tra & dong goi .zip:
       python pe_exam_kit/check_and_zip.py --folder <TEN_FOLDER_DE_YEU_CAU> --zip
  3. Khoi phuc template sach Q1.py..Q4.py:
       python pe_exam_kit/check_and_zip.py --reset
"""

from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
import zipfile
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_FOLDER_NAME = "PE_SUBMISSION_TEMPLATE"
EXPECTED_FILES = {"Q1.py", "Q2.py", "Q3.py", "Q4.py"}
STDLIB_MODULES = sys.stdlib_module_names
PERSONAL_ID_PATTERNS = [r"DE200497", r"NhatDQ", r"Dang\s+Quang\s+Nhat"]

TEMPLATE_BODIES = {
    "Q1.py": '''"""
NLP301c Practical Exam - Question 1
[QUY DINH PHONG THI FPTU DA NANG]
- KHONG ghi ten hoac MSSV trong ten file / folder / noi dung (tru khi de yeu cau).
- CHI dung thu vien chuan Python (vd: re, string, math, collections, itertools).
- TUYET DOI KHONG import nltk, spacy, numpy, pandas, scikit-learn hay goi pip!
"""

import re
import string
from collections import Counter


def solve_q1(text: str):
    """Sua ten ham va logic theo dung yeu cau de bai Q1."""
    if not text:
        return ""
    # TODO: Viet code giai Q1 tai day
    return re.sub(r"\\s+", " ", text).strip()


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    print(solve_q1(sample_input))
''',
    "Q2.py": '''"""
NLP301c Practical Exam - Question 2
[QUY DINH PHONG THI FPTU DA NANG]
- KHONG ghi ten hoac MSSV trong ten file / folder / noi dung (tru khi de yeu cau).
- CHI dung thu vien chuan Python (vd: re, string, math, collections, itertools).
- TUYET DOI KHONG import nltk, spacy, numpy, pandas, scikit-learn hay goi pip!
"""

import re
import string
from collections import Counter


def solve_q2(text: str):
    """Sua ten ham va logic theo dung yeu cau de bai Q2."""
    if not text:
        return []
    # TODO: Viet code giai Q2 tai day
    return text.split()


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    print(solve_q2(sample_input))
''',
    "Q3.py": '''"""
NLP301c Practical Exam - Question 3
[QUY DINH PHONG THI FPTU DA NANG]
- KHONG ghi ten hoac MSSV trong ten file / folder / noi dung (tru khi de yeu cau).
- CHI dung thu vien chuan Python (vd: re, string, math, collections, itertools).
- TUYET DOI KHONG import nltk, spacy, numpy, pandas, scikit-learn hay goi pip!
"""

import re
import string
from collections import Counter


def solve_q3(text: str):
    """Sua ten ham va logic theo dung yeu cau de bai Q3."""
    if not text:
        return []
    # TODO: Viet code giai Q3 tai day
    return re.findall(r"\\b\\w+\\b", text)


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    print(solve_q3(sample_input))
''',
    "Q4.py": '''"""
NLP301c Practical Exam - Question 4
[QUY DINH PHONG THI FPTU DA NANG]
- KHONG ghi ten hoac MSSV trong ten file / folder / noi dung (tru khi de yeu cau).
- CHI dung thu vien chuan Python (vd: re, string, math, collections, itertools).
- TUYET DOI KHONG import nltk, spacy, numpy, pandas, scikit-learn hay goi pip!
"""

import re
import string
from collections import Counter


def solve_q4(text: str):
    """Sua ten ham va logic theo dung yeu cau de bai Q4."""
    if not text:
        return False
    # TODO: Viet code giai Q4 tai day
    return True


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    print(solve_q4(sample_input))
''',
}


def reset_templates(target_dir: Path) -> None:
    target_dir.mkdir(parents=True, exist_ok=True)
    for fname, content in TEMPLATE_BODIES.items():
        (target_dir / fname).write_text(content, encoding="utf-8")
    print(f"[OK] Reset clean stdlib-only anonymous templates in: {target_dir}")


def _check_personal_id(text: str) -> list[str]:
    found = []
    for pat in PERSONAL_ID_PATTERNS:
        if re.search(pat, text, flags=re.IGNORECASE):
            found.append(pat)
    return found


def validate_submission(
    target_dir: Path,
    run_files: bool = True,
    allow_personal_id: bool = False,
) -> tuple[bool, list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not target_dir.exists() or not target_dir.is_dir():
        errors.append(f"Missing folder: {target_dir}")
        return False, errors, warnings

    if not allow_personal_id and _check_personal_id(target_dir.name):
        warnings.append(
            f"Folder '{target_dir.name}' contains personal name/roll number — "
            "ONLY use this name if the exam prompt explicitly requests it!"
        )

    entries = [p for p in target_dir.iterdir() if p.name != "__pycache__"]
    entry_names = {p.name for p in entries}

    missing = sorted(EXPECTED_FILES - entry_names)
    if missing:
        errors.append(f"Missing required files: {missing}")

    extra = sorted(entry_names - EXPECTED_FILES)
    if extra:
        warnings.append(
            f"Extra files/folders inside submission dir (remove unless exam explicitly gave them): {extra}"
        )

    for fname in sorted(EXPECTED_FILES & entry_names):
        fpath = target_dir / fname
        if not fpath.is_file():
            errors.append(f"{fname} is not a file")
            continue
        source = fpath.read_text(encoding="utf-8")

        if not allow_personal_id and _check_personal_id(source):
            warnings.append(
                f"{fname} contains personal name/roll number in text/comments — remove unless exam asks for it."
            )

        try:
            tree = ast.parse(source, filename=str(fpath))
        except SyntaxError as exc:
            errors.append(f"SyntaxError in {fname}: {exc}")
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top_mod = alias.name.split(".")[0]
                    if top_mod not in STDLIB_MODULES:
                        errors.append(
                            f"{fname} imports non-stdlib/3rd-party module '{alias.name}' — FORBIDDEN by PE Library Restriction!"
                        )
            elif isinstance(node, ast.ImportFrom) and node.module:
                top_mod = node.module.split(".")[0]
                if top_mod not in STDLIB_MODULES:
                    errors.append(
                        f"{fname} imports from non-stdlib/3rd-party module '{node.module}' — FORBIDDEN by PE Library Restriction!"
                    )

        if re.search(r"[A-Za-z]:\\\\|[A-Za-z]:/", source):
            warnings.append(f"{fname} may contain hardcoded Windows absolute path")
        if "TODO:" in source:
            warnings.append(f"{fname} still contains 'TODO:' marker")

        if run_files:
            proc = subprocess.run(
                [sys.executable, str(fpath)],
                cwd=str(target_dir),
                capture_output=True,
                text=True,
                timeout=30,
            )
            if proc.returncode != 0:
                errors.append(f"Runtime failure in {fname} (exit {proc.returncode}): {proc.stderr.strip()}")

    return len(errors) == 0, errors, warnings


def create_submission_zip(
    target_dir: Path,
    zip_path: Path | None = None,
    include_extra_allowed: bool = False,
) -> Path:
    if zip_path is None:
        zip_path = target_dir.parent / f"{target_dir.name}.zip"

    allowed = set(EXPECTED_FILES)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for item in sorted(target_dir.iterdir()):
            if item.name == "__pycache__" or item.suffix == ".pyc":
                continue
            if item.is_file() and (item.name in allowed or include_extra_allowed):
                arcname = f"{target_dir.name}/{item.name}"
                zf.write(item, arcname=arcname)
    return zip_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and package NLP301c PE submission.")
    parser.add_argument(
        "--folder",
        default=DEFAULT_FOLDER_NAME,
        help=f"Submission folder name or path (default: {DEFAULT_FOLDER_NAME}).",
    )
    parser.add_argument("--zip", action="store_true", help="Create <folder>.zip after validation.")
    parser.add_argument("--reset", action="store_true", help="Reset Q1.py..Q4.py to clean stdlib-only templates.")
    parser.add_argument("--no-run", action="store_true", help="Skip executing Q1.py..Q4.py during check.")
    parser.add_argument(
        "--allow-id",
        action="store_true",
        help="Allow personal name/roll number in folder/files (only if exam explicitly asks).",
    )
    args = parser.parse_args()

    target_dir = Path(args.folder)
    if not target_dir.is_absolute():
        target_dir = ROOT_DIR / target_dir

    if args.reset:
        reset_templates(target_dir)
        return 0

    ok, errors, warnings = validate_submission(
        target_dir=target_dir,
        run_files=not args.no_run,
        allow_personal_id=args.allow_id,
    )
    print(f"=== VALIDATING SUBMISSION FOLDER: {target_dir.name} ===")
    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")

    if not ok:
        print("\n>>> SUBMISSION CHECK FAILED! Fix errors above before submitting. <<<")
        return 1

    print("[PASS] Folder structure, stdlib-only imports, anonymity, syntax, and execution all OK!")

    if args.zip:
        zpath = create_submission_zip(target_dir=target_dir)
        with zipfile.ZipFile(zpath, "r") as zf:
            names = zf.namelist()
        print(f"[PASS] Created clean archive: {zpath}")
        print(f"       Archive contents     : {names}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
