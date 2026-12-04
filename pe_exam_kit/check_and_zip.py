"""
NLP301c PE - Submission Validator, Zipper & Template Reset Tool
=================================================================
Thong tin thi sinh:
  - Ho ten : Dang Quang Nhat
  - MSSV   : DE200497
  - Folder : NhatDQ_DE200497_NLP301c

Cach dung:
  1. Kiem tra & chay thu Q1.py..Q4.py:
       python pe_exam_kit/check_and_zip.py
  2. Kiem tra & dong goi file NhatDQ_DE200497_NLP301c.zip:
       python pe_exam_kit/check_and_zip.py --zip
  3. Khoi phuc lai template sach Q1.py..Q4.py truoc khi bat dau de moi:
       python pe_exam_kit/check_and_zip.py --reset
"""

from __future__ import annotations

import argparse
import ast
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
SUBMISSION_FOLDER_NAME = "NhatDQ_DE200497_NLP301c"
SUBMISSION_DIR = ROOT_DIR / SUBMISSION_FOLDER_NAME
EXPECTED_FILES = {"Q1.py", "Q2.py", "Q3.py", "Q4.py"}
FORBIDDEN_IMPORTS = {"nlp_pe_lib", "core_templates"}

TEMPLATE_BODIES = {
    "Q1.py": '''"""
NLP301c Practical Exam - Question 1
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Doc ky de: Q1 yeu cau viet HAM (return ket qua) hay SCRIPT (print / input())?
2. File phai TU CHUA (self-contained): CHI import thu vien chuan / nltk / spacy.
   TUYET DOI KHONG import file ngoai va KHONG goi nltk.download() trong file nay.
3. Kiem tra edge cases: chuoi rong "", toan khoang trang "   ", dau cau dinh tu, hoa/thuong.
4. Nho Ctrl+S va chay thu `python Q1.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q1(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q1."""
    if not text:
        return ""
    # TODO: Viet code giai Q1 tai day
    return re.sub(r"\\s+", " ", text).strip()


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q1(sample_input)
    print(result)
''',
    "Q2.py": '''"""
NLP301c Practical Exam - Question 2
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Doc ky de: Q2 yeu cau viet HAM (return ket qua) hay SCRIPT (print / doc file)?
2. Neu doc/ghi file (vd upper.txt -> lower.txt): dung duong dan tuong doi + encoding="utf-8".
3. File phai TU CHUA (self-contained): KHONG import module tu tao ngoai thu muc nop bai.
4. Nho Ctrl+S va chay thu `python Q2.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q2(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q2."""
    if not text:
        return []
    # TODO: Viet code giai Q2 tai day
    return text.split()


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q2(sample_input)
    print(result)
''',
    "Q3.py": '''"""
NLP301c Practical Exam - Question 3
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Q3 thuong la: Regex pattern, loc tu/cau (stopwords, prefix, search), hoac NLTK/spaCy.
2. Luu y: re.findall tra ve group (...) neu co capture group -> dung (?:...) neu gom nhom!
3. Giu thu tu + khu trung lap: list(dict.fromkeys(items))
4. Nho Ctrl+S va chay thu `python Q3.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q3(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q3."""
    if not text:
        return []
    # TODO: Viet code giai Q3 tai day
    return re.findall(r"\\b\\w+\\b", text)


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q3(sample_input)
    print(result)
''',
    "Q4.py": '''"""
NLP301c Practical Exam - Question 4
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Q4 thuong la: Logic True/False (IPv4, Isogram, Repeated question), 2D array, hoac spaCy/NLTK.
2. Neu dung mang 2 chieu set: [[set() for _ in range(cols)] for _ in range(rows)]
3. Neu dung spaCy: nlp = spacy.load("en_core_web_sm") (KHONG goi spacy download trong code nop).
4. Nho Ctrl+S va chay thu `python Q4.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q4(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q4."""
    if not text:
        return False
    # TODO: Viet code giai Q4 tai day
    return True


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q4(sample_input)
    print(result)
''',
}


def reset_templates(target_dir: Path = SUBMISSION_DIR) -> None:
    target_dir.mkdir(parents=True, exist_ok=True)
    for fname, content in TEMPLATE_BODIES.items():
        (target_dir / fname).write_text(content, encoding="utf-8")
    print(f"[OK] Reset clean templates in: {target_dir}")


def validate_submission(target_dir: Path = SUBMISSION_DIR, run_files: bool = True) -> tuple[bool, list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not target_dir.exists() or not target_dir.is_dir():
        errors.append(f"Missing folder: {target_dir}")
        return False, errors, warnings

    if target_dir.name != SUBMISSION_FOLDER_NAME:
        errors.append(f"Folder name must be '{SUBMISSION_FOLDER_NAME}', got '{target_dir.name}'")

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

        try:
            tree = ast.parse(source, filename=str(fpath))
        except SyntaxError as exc:
            errors.append(f"SyntaxError in {fname}: {exc}")
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.split(".")[0] in FORBIDDEN_IMPORTS:
                        errors.append(f"{fname} imports forbidden local helper '{alias.name}'")
            elif isinstance(node, ast.ImportFrom) and node.module:
                if node.module.split(".")[0] in FORBIDDEN_IMPORTS:
                    errors.append(f"{fname} imports from forbidden local helper '{node.module}'")
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                if (
                    node.func.attr == "download"
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == "nltk"
                ):
                    errors.append(f"{fname} calls nltk.download() — will fail/hang in offline grading!")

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
                timeout=300,
            )
            if proc.returncode != 0:
                errors.append(f"Runtime failure in {fname} (exit {proc.returncode}): {proc.stderr.strip()}")

    return len(errors) == 0, errors, warnings


def create_submission_zip(
    target_dir: Path = SUBMISSION_DIR,
    zip_path: Path | None = None,
    include_extra_allowed: bool = False,
) -> Path:
    if zip_path is None:
        zip_path = ROOT_DIR / f"{SUBMISSION_FOLDER_NAME}.zip"

    allowed = set(EXPECTED_FILES)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for item in sorted(target_dir.iterdir()):
            if item.name == "__pycache__" or item.suffix == ".pyc":
                continue
            if item.is_file() and (item.name in allowed or include_extra_allowed):
                arcname = f"{SUBMISSION_FOLDER_NAME}/{item.name}"
                zf.write(item, arcname=arcname)
    return zip_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and package NLP301c PE submission.")
    parser.add_argument("--zip", action="store_true", help="Create NhatDQ_DE200497_NLP301c.zip after validation.")
    parser.add_argument("--reset", action="store_true", help="Reset Q1.py..Q4.py to clean exam templates.")
    parser.add_argument("--no-run", action="store_true", help="Skip executing Q1.py..Q4.py during check.")
    args = parser.parse_args()

    if args.reset:
        reset_templates()
        return 0

    ok, errors, warnings = validate_submission(run_files=not args.no_run)
    print(f"=== VALIDATING SUBMISSION FOLDER: {SUBMISSION_FOLDER_NAME} ===")
    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")

    if not ok:
        print("\n>>> SUBMISSION CHECK FAILED! Fix errors above before submitting. <<<")
        return 1

    print("[PASS] Folder structure, syntax, offline imports, and execution all OK!")

    if args.zip:
        zpath = create_submission_zip()
        with zipfile.ZipFile(zpath, "r") as zf:
            names = zf.namelist()
        print(f"[PASS] Created clean archive: {zpath}")
        print(f"       Archive contents     : {names}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
