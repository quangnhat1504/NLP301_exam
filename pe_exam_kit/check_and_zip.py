r"""
NLP301c PE - Submission Validator, Cleaner, Zipper & Safe Template Initializer
==============================================================================
Cong dung chinh trong phong thi:
  1. --init  : Tao cac file Q1.py..Q4.py CON THIEU (KHONG bao gio ghi de code da viet!).
  2. (default): Kiem tra toan dien thu muc nop bai:
                - Du 4 file Q1.py..Q4.py, khong file rac
                - AST cam thu vien ngoai stdlib (nltk, spacy, numpy, pandas, sklearn...)
                - Kiem tra an danh (canh bao neu lo ten/MSSV khi khong bat --allow-id)
                - Canh bao duong dan cung C:\..., con TODO:, chua sua ten ham solve_q*, quen return (None)
                - Phat hien input() de khong bi treo khi auto-run, bat TimeoutExpired (lap vo tan)
                - Chay thu Q1.py..Q4.py va in ngan stdout de doi chieu ket qua
  3. --clean : Don sach __pycache__, *.pyc, .DS_Store, Thumbs.db trong folder nop bai.
  4. --zip   : Kiem tra xong va dong goi file <folder>.zip chuan 1 lop thu muc.
"""

from __future__ import annotations

import argparse
import ast
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_FOLDER_NAME = "PE_SUBMISSION_TEMPLATE"
EXPECTED_FILES = {"Q1.py", "Q2.py", "Q3.py", "Q4.py"}
STDLIB_MODULES = sys.stdlib_module_names
PERSONAL_ID_PATTERNS = [r"DE200497", r"NhatDQ", r"Dang\s+Quang\s+Nhat"]
JUNK_FILENAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}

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


def init_missing_templates(target_dir: Path) -> None:
    """Chi tao thu muc va cac file Q1.py..Q4.py con thieu; KHONG ghi de file da co."""
    target_dir.mkdir(parents=True, exist_ok=True)
    created, skipped = [], []
    for fname, content in TEMPLATE_BODIES.items():
        fpath = target_dir / fname
        if fpath.exists():
            skipped.append(fname)
        else:
            fpath.write_text(content, encoding="utf-8")
            created.append(fname)
    print(f"[OK] Target folder: {target_dir}")
    if created:
        print(f"     Created templates : {created}")
    if skipped:
        print(f"     Kept existing     : {skipped} (khong ghi de code hien co)")


def safe_reset_templates(target_dir: Path, force: bool = False) -> bool:
    """Reset template voi co che bao ve: hoi xac nhan & backup file cu truoc khi ghi de."""
    target_dir.mkdir(parents=True, exist_ok=True)
    existing = [target_dir / fname for fname in sorted(EXPECTED_FILES) if (target_dir / fname).exists()]
    if existing and not force:
        ans = input(
            f"[CONFIRM] Ghi de {len(existing)} file trong '{target_dir.name}'? "
            "Nhap 'RESET' de xac nhan (mac dinh huy): "
        ).strip()
        if ans != "RESET":
            print("[ABORT] Da huy reset — code cua ban van an toan.")
            return False

    if existing:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = target_dir.parent / f".backup_{target_dir.name}_{stamp}"
        backup_dir.mkdir(parents=True, exist_ok=True)
        for fpath in existing:
            shutil.copy2(fpath, backup_dir / fpath.name)
        print(f"[BACKUP] Da sao luu code cu tai: {backup_dir}")

    for fname, content in TEMPLATE_BODIES.items():
        (target_dir / fname).write_text(content, encoding="utf-8")
    print(f"[OK] Reset clean stdlib-only templates in: {target_dir}")
    return True


def clean_submission_junk(target_dir: Path) -> list[str]:
    """Xoa __pycache__, *.pyc, file rac he thong ben trong thu muc nop bai."""
    if not target_dir.exists() or not target_dir.is_dir():
        return []
    removed: list[str] = []
    for item in list(target_dir.rglob("*")):
        if not item.exists():
            continue
        if item.is_dir() and item.name == "__pycache__":
            shutil.rmtree(item)
            removed.append(str(item.relative_to(target_dir)))
        elif item.is_file() and (item.suffix == ".pyc" or item.name in JUNK_FILENAMES):
            item.unlink()
            removed.append(str(item.relative_to(target_dir)))
    return removed


def _check_personal_id(text: str) -> list[str]:
    return [pat for pat in PERSONAL_ID_PATTERNS if re.search(pat, text, flags=re.IGNORECASE)]


def _uses_interactive_input(tree: ast.AST) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "input":
            return True
    return False


def _inspect_ast(fname: str, tree: ast.AST) -> tuple[list[str], list[str], bool]:
    """Kiem tra import stdlib-only, ham quen return, va co goi input() khong."""
    errs: list[str] = []
    warns: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in STDLIB_MODULES:
                    errs.append(
                        f"{fname} imports non-stdlib/3rd-party module '{alias.name}' — FORBIDDEN by PE Library Restriction!"
                    )
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] not in STDLIB_MODULES:
                errs.append(
                    f"{fname} imports from non-stdlib/3rd-party module '{node.module}' — FORBIDDEN by PE Library Restriction!"
                )
        elif isinstance(node, ast.FunctionDef):
            has_return = any(
                isinstance(sub, (ast.Return, ast.Yield))
                for sub in ast.walk(node)
            )
            if not has_return:
                warns.append(f"{fname}: function '{node.name}()' has no 'return' statement (will return None!)")

    return errs, warns, _uses_interactive_input(tree)


def _run_question_file(fpath: Path, target_dir: Path, timeout_sec: int = 10) -> tuple[str | None, str]:
    """Chay thu 1 file Q*.py, bat TimeoutExpired va tra ve (error_or_None, stdout_preview)."""
    try:
        proc = subprocess.run(
            [sys.executable, str(fpath)],
            cwd=str(target_dir),
            capture_output=True,
            text=True,
            timeout=timeout_sec,
        )
    except subprocess.TimeoutExpired:
        return (
            f"Timeout in {fpath.name} (>{timeout_sec}s) — check for infinite loop (`while` without break)!",
            "",
        )
    if proc.returncode != 0:
        err_msg = proc.stderr.strip() or proc.stdout.strip() or f"exit code {proc.returncode}"
        return f"Runtime failure in {fpath.name} (exit {proc.returncode}): {err_msg}", ""

    lines = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    preview = " | ".join(lines[:3])
    if len(lines) > 3:
        preview += f" (+{len(lines) - 3} more lines)"
    return None, preview


def validate_submission(
    target_dir: Path,
    run_files: bool = True,
    allow_personal_id: bool = False,
) -> tuple[bool, list[str], list[str], dict[str, str]]:
    errors: list[str] = []
    warnings: list[str] = []
    outputs: dict[str, str] = {}

    if not target_dir.exists() or not target_dir.is_dir():
        errors.append(f"Missing folder: {target_dir}")
        return False, errors, warnings, outputs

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

        ast_errs, ast_warns, uses_input = _inspect_ast(fname, tree)
        errors.extend(ast_errs)
        warnings.extend(ast_warns)

        if re.search(r"[A-Za-z]:\\\\|[A-Za-z]:/", source):
            warnings.append(f"{fname} may contain hardcoded Windows absolute path")
        if "TODO:" in source:
            warnings.append(f"{fname} still contains 'TODO:' marker")

        if run_files:
            if uses_input:
                warnings.append(f"{fname} uses input() — skipped auto-run (run `python {target_dir.name}/{fname}` manually).")
                continue
            run_err, preview = _run_question_file(fpath, target_dir)
            if run_err:
                errors.append(run_err)
            else:
                outputs[fname] = preview
                if preview == "None":
                    warnings.append(f"{fname} printed 'None' — check missing return value!")

    return len(errors) == 0, errors, warnings, outputs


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
            if item.name == "__pycache__" or item.suffix == ".pyc" or item.name in JUNK_FILENAMES:
                continue
            if item.is_file() and (item.name in allowed or include_extra_allowed):
                zf.write(item, arcname=f"{target_dir.name}/{item.name}")
    return zip_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate, clean, and package NLP301c PE submission.")
    parser.add_argument(
        "--folder",
        default=DEFAULT_FOLDER_NAME,
        help=f"Submission folder name or path (default: {DEFAULT_FOLDER_NAME}).",
    )
    parser.add_argument("--init", action="store_true", help="Create missing Q1.py..Q4.py safely without overwriting existing files.")
    parser.add_argument("--clean", action="store_true", help="Remove __pycache__, *.pyc, and system junk files inside folder.")
    parser.add_argument("--zip", action="store_true", help="Create <folder>.zip after validation.")
    parser.add_argument("--include-extra", action="store_true", help="Include non-Q*.py files (e.g. .txt data files) in zip.")
    parser.add_argument("--no-run", action="store_true", help="Skip executing Q1.py..Q4.py during check.")
    parser.add_argument("--allow-id", action="store_true", help="Allow personal name/roll number (only if exam asks).")
    parser.add_argument("--reset", action="store_true", help="Overwrite Q1.py..Q4.py (asks confirmation & creates backup).")
    parser.add_argument("--force", action="store_true", help="Skip interactive prompt for --reset (still creates backup).")
    args = parser.parse_args()

    target_dir = Path(args.folder)
    if not target_dir.is_absolute():
        target_dir = ROOT_DIR / target_dir

    if args.init:
        init_missing_templates(target_dir)
        return 0

    if args.reset:
        return 0 if safe_reset_templates(target_dir, force=args.force) else 1

    if args.clean:
        removed = clean_submission_junk(target_dir)
        print(f"[CLEAN] Removed {len(removed)} junk item(s) in {target_dir.name}: {removed}")
        if not args.zip:
            # Continue to validate after cleaning so user gets full status
            pass

    ok, errors, warnings, outputs = validate_submission(
        target_dir=target_dir,
        run_files=not args.no_run,
        allow_personal_id=args.allow_id,
    )
    print(f"=== VALIDATING SUBMISSION FOLDER: {target_dir.name} ===")
    for fname, preview in sorted(outputs.items()):
        print(f"[OUT]  {fname}: {preview or '(no stdout)'}")
    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")

    if not ok:
        print("\n>>> SUBMISSION CHECK FAILED! Fix errors above before submitting. <<<")
        return 1

    print("[PASS] Folder structure, stdlib-only imports, anonymity, syntax, and execution all OK!")

    if args.zip:
        zpath = create_submission_zip(target_dir=target_dir, include_extra_allowed=args.include_extra)
        with zipfile.ZipFile(zpath, "r") as zf:
            names = zf.namelist()
        print(f"[PASS] Created clean archive: {zpath}")
        print(f"       Archive contents     : {names}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
