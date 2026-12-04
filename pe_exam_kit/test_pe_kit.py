"""
Bo unit test cho pe_exam_kit (100% pure Python stdlib: nlp_pe_lib + sample_pdf_solutions + check_and_zip).
Chay: python pe_exam_kit/test_pe_kit.py
"""

from __future__ import annotations

import ast
import sys
import tempfile
import zipfile
from pathlib import Path

import check_and_zip
import nlp_pe_lib as lib
import sample_pdf_solutions as pdf_sol


def test_lib_core() -> None:
    # Nhom 1
    assert lib.normalize_sentence_case("   nATURAL   LANGUAGE  is FUN. ") == "Natural language is fun."
    assert lib.remove_digits("Room 101 floor 2!") == "Room floor !"
    assert lib.remove_consecutive_chars("heyyy!!!") == "hey!"
    assert lib.remove_consecutive_words("This this is is a test") == "This is a test"
    assert lib.clean_word_list("The quick, brown fox!") == ["The", "quick", "brown", "fox"]

    # Nhom 2
    assert lib.word_frequency("Cat cat dog!") == {"cat": 2, "dog": 1}
    assert lib.term_frequency("Cat cat dog") == ["cat: 0.67", "dog: 0.33"]
    assert lib.jaccard_similarity("I love NLP", "I love AI") == 0.5
    assert lib.count_unique_bigrams("a b a b") == 2
    assert lib.word_length_counts("AI makes language processing easier") == {
        2: 1, 5: 1, 6: 1, 8: 1, 10: 1
    }
    assert lib.words_at_least_k_times(["a", "b", "a", "a", "c"], 3) == ["a"]
    assert lib.word_percentage("the", "the cat and the dog") == 40.0
    assert lib.sort_by_frequency(["b", "a", "b", "c"]) == ["a", "c", "b"]

    # Nhom 3
    assert lib.extract_emails("Mail dev@fpt.edu.vn or admin@ai.org") == ["dev@fpt.edu.vn", "admin@ai.org"]
    assert lib.extract_usernames("Hi @alice, @bob and @alice!") == ["alice", "bob"]
    assert lib.extract_tags("Buy $AAPL and $GOOG") == ["$AAPL", "$GOOG"]
    assert lib.extract_alnum_with_digit("a1 #3 item4 hello") == ["a1", "item4"]
    assert lib.extract_job_titles("We are hiring Data Scientist and Junior Developer") == [
        "Data Scientist", "Junior Developer"
    ]
    assert lib.extract_titlecase_words("Apple announces new AI System in California.") == [
        "Apple", "System", "California"
    ]
    assert lib.has_at_least_three_digits("a1b2c3") is True
    assert lib.has_at_least_three_digits("a1b2") is False
    assert lib.starts_lower_ends_2digits_or_3vowels("code12") is True
    assert lib.starts_lower_ends_2digits_or_3vowels("queue") is True
    assert lib.starts_lower_ends_2digits_or_3vowels("Queue") is False

    # Nhom 4
    assert lib.unique_preserve_order([3, 1, 2, 1]) == [3, 1, 2]
    assert lib.extract_keywords("This is a test.", ["this", "is", "a"]) == ["test"]
    assert len(lib.search_sentences("Hello! Python is cool. Python rocks?", "python")) == 2
    assert lib.match_prefix(["Pretest", "predict", "apple"], "pre") == ["predict", "Pretest"]
    assert lib.first_last_chars("xin chao viet nam, chao cac ban") == [
        "xn", "co", "vt", "n,", "co", "cc", "bn"
    ]
    assert lib.first2_last2_chars("hello world cat code") == ["helo", "wold", "code"]
    assert lib.double_vowels_with_l("cat") == "calat"
    assert lib.shorten_text("the cat and the dog", 1) == "cat and dog"
    assert lib.longest_word_per_sentence("AI is transforming industries. NLP is very powerful!") == [
        "transforming", "powerful"
    ]

    # Nhom 5
    assert lib.is_spam("buy buy buy buy now") is True
    assert lib.is_same_word_usage("Hello world", "world hello") is True
    assert lib.has_repeated_question("Why? How? Why?") is True
    assert lib.is_isogram("Machine") is True
    assert lib.is_isogram("Success") is False
    assert lib.is_valid_ipv4("192.168.1.25") is True
    assert lib.is_valid_ipv4("192.168.1.-5") is False
    grid = lib.build_word_vowels(["cat", "dog", "code"])
    assert grid[3][1] == {"cat", "dog"}
    assert grid[4][2] == {"code"}

    # Nhom 6 (100% pure stdlib NLP replacements)
    assert lib.split_punctuation("can't.") == ["can", "'", "t", "."]
    assert lib.short_words_by_freq("a a a is is on hello") == ["a", "is", "on"]
    assert lib.extract_personal_pronouns("John is happy. He told his mom. She was elated") == ["He", "She"]
    assert lib.remove_common_stopwords("This is a simple NLP test in 2026!") == ["this", "simple", "nlp", "test"]


def test_pdf_samples_pure_stdlib() -> None:
    assert pdf_sol.match_q1_part1("abc123") is True
    assert pdf_sol.match_q1_part1("abc12") is False
    assert pdf_sol.match_q1_part2("a12") is True
    assert pdf_sol.match_q1_part2("baeu") is True
    assert pdf_sol.find_words_at_least_3_times(["geeks", "a", "geeks", "geeks"]) == ["geeks"]
    assert pdf_sol.concat_first_last("xin chao viet nam, chao cac ban") == [
        "xn", "co", "vt", "n,", "co", "cc", "bn"
    ]
    assert pdf_sol.extract_pronouns("He told his mom. She was elated") == ["He", "She"]


def test_validator_rules_and_zipper() -> None:
    template_dir = check_and_zip.ROOT_DIR / check_and_zip.DEFAULT_FOLDER_NAME
    ok, errors, _ = check_and_zip.validate_submission(template_dir, run_files=True)
    assert ok, f"Template folder validation failed: {errors}"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        tmp_zip = tmp_path / "test.zip"
        check_and_zip.create_submission_zip(template_dir, zip_path=tmp_zip)
        with zipfile.ZipFile(tmp_zip, "r") as zf:
            names = sorted(zf.namelist())
        assert names == [
            "PE_SUBMISSION_TEMPLATE/Q1.py",
            "PE_SUBMISSION_TEMPLATE/Q2.py",
            "PE_SUBMISSION_TEMPLATE/Q3.py",
            "PE_SUBMISSION_TEMPLATE/Q4.py",
        ]

        # Ensure 3rd-party imports (like nltk / numpy) are rejected by validator
        bad_dir = tmp_path / "PaperNo_1"
        check_and_zip.reset_templates(bad_dir)
        (bad_dir / "Q1.py").write_text("import nltk\nprint('x')\n", encoding="utf-8")
        ok_bad, errs_bad, _ = check_and_zip.validate_submission(bad_dir, run_files=False)
        assert not ok_bad and any("non-stdlib" in e for e in errs_bad)

        # Ensure personal ID in folder name triggers warning reminder (allowed when exam requests it)
        id_dir = tmp_path / "NhatDQ_DE200497_NLP301c"
        check_and_zip.reset_templates(id_dir)
        ok_id, errs_id, warns_id = check_and_zip.validate_submission(id_dir, run_files=False)
        assert ok_id and not errs_id and any("personal name/roll number" in w for w in warns_id)


def test_study_and_kit_stdlib_only() -> None:
    root = check_and_zip.ROOT_DIR
    local_modules = {
        "check_and_zip",
        "nlp_pe_lib",
        "sample_pdf_solutions",
        "core_templates",
    }
    allowed = sys.stdlib_module_names | local_modules
    targets = (
        list((root / "pe_exam_kit").glob("*.py"))
        + list((root / "PE_SUBMISSION_TEMPLATE").glob("*.py"))
        + list((root / "NhatDQ_DE200497_NLP301c").glob("*.py"))
        + [
            root / "core_templates.py",
            root / "group1_clean_normalize.py",
            root / "group2_frequency_similarity.py",
            root / "group3_regex_extraction.py",
            root / "group4_filter_dedup_search.py",
            root / "group5_logic_check.py",
            root / "group6_stdlib_nlp.py",
            root / "practice_day1.py",
            root / "practice_day2.py",
            root / "practice_day3.py",
            root / "practice_day4.py",
            root / "test_samples.py",
        ]
    )
    for fpath in targets:
        assert fpath.exists(), f"Missing file: {fpath}"
        tree = ast.parse(fpath.read_text(encoding="utf-8"), filename=str(fpath))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    assert top in allowed, f"{fpath.name} imports non-stdlib module: {alias.name}"
            elif isinstance(node, ast.ImportFrom) and node.module:
                top = node.module.split(".")[0]
                assert top in allowed, f"{fpath.name} imports from non-stdlib module: {node.module}"


if __name__ == "__main__":
    test_lib_core()
    print("[PASS] nlp_pe_lib stdlib core tests")
    test_pdf_samples_pure_stdlib()
    print("[PASS] sample_pdf_solutions (pure stdlib) tests")
    test_validator_rules_and_zipper()
    print("[PASS] check_and_zip stdlib-only, anonymity & zip tests")
    test_study_and_kit_stdlib_only()
    print("[PASS] All kit, templates, and practice files are 100% pure stdlib!")
    print("\n>>> ALL PE KIT TESTS PASSED! <<<")
