"""
Loi giai & Kiem thu cho 4 cau mau trong tai lieu NLP301c PE INSTRUCTIONS (PDF)
"""

import re
from collections import Counter


# ------------------------------------------------------------------------------
# Question 1 (2 marks):
# 1. Any string that contains at least three digits
# 2. Any string that starts with one lowercase character, and either ends with
#    two digits or with three vowels
# ------------------------------------------------------------------------------
REGEX_Q1_AT_LEAST_3_DIGITS = r"^(?:.*\d){3,}"
REGEX_Q1_LOWER_END_2DIGITS_OR_3VOWELS = r"^[a-z].*(?:\d{2}|[aeiouAEIOU]{3})$"


def match_q1_part1(text: str) -> bool:
    return bool(re.search(REGEX_Q1_AT_LEAST_3_DIGITS, text))


def match_q1_part2(text: str) -> bool:
    return bool(re.search(REGEX_Q1_LOWER_END_2DIGITS_OR_3VOWELS, text))


# ------------------------------------------------------------------------------
# Question 2 (2 marks):
# Find all words that occur at least three times.
# Sample input: ["geeks", "for", "geeks", "a", "portal", "to", "learn", "can",
#                "be", "computer", "science", "zoom", "yup", "fire", "in", "be",
#                "data", "geeks"]
# Sample output: The word that occurs most is: geeks
# ------------------------------------------------------------------------------
def find_words_at_least_3_times(words: list[str]) -> list[str]:
    counts = Counter(words)
    seen = set()
    result = []
    for w in words:
        if counts[w] >= 3 and w not in seen:
            seen.add(w)
            result.append(w)
    return result


# ------------------------------------------------------------------------------
# Question 3 (3 marks):
# Concatenate the first and the last characters of each word that has >= 3 chars.
# Input:  'xin chao viet nam, chao cac ban'
# Output: ['xn', 'co', 'vt', 'n,', 'co', 'cc', 'bn']
# ------------------------------------------------------------------------------
def concat_first_last(text_or_words) -> list[str]:
    words = text_or_words.split() if isinstance(text_or_words, str) else list(text_or_words)
    return [w[0] + w[-1] for w in words if len(w) >= 3]


# ------------------------------------------------------------------------------
# Question 4 (3 marks):
# Extract and print all the pronouns in the text.
# Input:  "John is happy finally. He had landed his dream job finally. He told his mom. She was elated"
# Output:
#   He
#   He
#   She
# Note: Sample output keeps personal pronouns (PRP: He, He, She) and excludes
#       possessive determiners/pronouns like "his" (PRP$ / Poss=Yes).
# ------------------------------------------------------------------------------
def extract_pronouns(text: str) -> list[str]:
    import spacy

    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    return [
        t.text
        for t in doc
        if t.pos_ == "PRON" and t.tag_ == "PRP" and t.morph.get("Poss") != ["Yes"]
    ]


if __name__ == "__main__":
    # Q1 tests
    assert match_q1_part1("abc1d2e3") is True
    assert match_q1_part1("ab12") is False
    assert match_q1_part2("hello99") is True
    assert match_q1_part2("a_queue") is True
    assert match_q1_part2("Hello99") is False
    assert match_q1_part2("abc1") is False

    # Q2 tests
    sample_q2 = [
        "geeks", "for", "geeks", "a", "portal", "to", "learn", "can", "be",
        "computer", "science", "zoom", "yup", "fire", "in", "be", "data", "geeks",
    ]
    q2_res = find_words_at_least_3_times(sample_q2)
    assert q2_res == ["geeks"]
    print("Q2 Output:", f"The word that occurs most is: {', '.join(q2_res)}")

    # Q3 tests
    q3_res = concat_first_last("xin chao viet nam, chao cac ban")
    assert q3_res == ["xn", "co", "vt", "n,", "co", "cc", "bn"]
    print("Q3 Output:", q3_res)

    # Q4 tests
    sample_q4 = (
        "John is happy finally. He had landed his dream job finally. "
        "He told his mom. She was elated"
    )
    q4_res = extract_pronouns(sample_q4)
    assert q4_res == ["He", "He", "She"]
    print("Q4 Output:")
    for p in q4_res:
        print(p)

    print("\nALL SAMPLE PDF TESTS PASSED!")
