"""
Bo unit test cho pe_exam_kit (nlp_pe_lib + sample_pdf_solutions + check_and_zip).
Chay: python pe_exam_kit/test_pe_kit.py
"""

from __future__ import annotations

import tempfile
import zipfile
from pathlib import Path

import check_and_zip
import nlp_pe_lib as lib
import sample_pdf_solutions as pdf_sol


def test_lib_core() -> None:
    lib.configure_offline_nltk_data()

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

    # Nhom 3
    assert lib.extract_emails("Mail dev@fpt.edu.vn or admin@ai.org") == ["dev@fpt.edu.vn", "admin@ai.org"]
    assert lib.extract_usernames("Hi @alice, @bob and @alice!") == ["alice", "bob"]
    assert lib.extract_tags("Buy $AAPL and $GOOG") == ["$AAPL", "$GOOG"]
    assert lib.extract_alnum_with_digit("a1 #3 item4 hello") == ["a1", "item4"]
    assert lib.extract_job_titles("We are hiring Data Scientist and Junior Developer") == [
        "Data Scientist", "Junior Developer"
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

    # Nhom 6 (NLTK + spaCy)
    assert lib.split_punctuation_nltk("can't.") == ["can", "'", "t", "."]
    assert lib.short_words_freqdist("a a a is is on hello") == ["a", "is", "on"]
    assert lib.extract_nouns_spacy("James works at Microsoft.") == ["James", "Microsoft"]
    assert lib.extract_entities_spacy("Apple Inc. is in California.") == [
        ("Apple Inc.", "ORG"), ("California", "GPE")
    ]
    assert lib.extract_personal_pronouns(
        "John is happy. He told his mom. She was elated"
    ) == ["He", "She"]


def test_pdf_samples() -> None:
    assert pdf_sol.match_q1_part1("abc123") is True
    assert pdf_sol.match_q1_part1("abc12") is False
    assert pdf_sol.match_q1_part2("a12") is True
    assert pdf_sol.match_q1_part2("baeu") is True
    assert pdf_sol.find_words_at_least_3_times(["geeks", "a", "geeks", "geeks"]) == ["geeks"]
    assert pdf_sol.concat_first_last("xin chao viet nam, chao cac ban") == [
        "xn", "co", "vt", "n,", "co", "cc", "bn"
    ]
    assert pdf_sol.extract_pronouns("He told his mom. She was elated") == ["He", "She"]


def test_validator_and_zipper() -> None:
    ok, errors, _ = check_and_zip.validate_submission(run_files=True)
    assert ok, f"Template folder validation failed: {errors}"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_zip = Path(tmp) / "test.zip"
        check_and_zip.create_submission_zip(zip_path=tmp_zip)
        with zipfile.ZipFile(tmp_zip, "r") as zf:
            names = sorted(zf.namelist())
        assert names == [
            "NhatDQ_DE200497_NLP301c/Q1.py",
            "NhatDQ_DE200497_NLP301c/Q2.py",
            "NhatDQ_DE200497_NLP301c/Q3.py",
            "NhatDQ_DE200497_NLP301c/Q4.py",
        ]


if __name__ == "__main__":
    test_lib_core()
    print("[PASS] nlp_pe_lib core + NLTK/spaCy tests")
    test_pdf_samples()
    print("[PASS] sample_pdf_solutions tests")
    test_validator_and_zipper()
    print("[PASS] check_and_zip validator & archive structure tests")
    print("\n>>> ALL PE KIT TESTS PASSED! <<<")
