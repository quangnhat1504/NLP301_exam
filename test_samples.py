"""
Bộ kịch bản kiểm thử (Test Runner) cho toàn bộ các hàm cốt lõi NLP301
"""
import sys
from core_templates import (
    normalize_sentence_case,
    remove_digits,
    remove_consecutive_chars,
    remove_consecutive_words,
    tokenize_clean,
    word_frequency,
    term_frequency,
    jaccard_similarity,
    count_unique_bigrams,
    word_length_counts,
    extract_emails,
    extract_usernames,
    extract_tags,
    extract_alnum_with_digit,
    extract_job_titles,
    unique_preserve_order,
    extract_keywords,
    search_sentences,
    match_prefix,
    is_spam,
    is_same_word_usage,
    has_repeated_question,
    is_isogram,
    is_valid_ipv4,
    tokenize_wordpunct,
    get_top_words_freqdist,
    extract_personal_pronouns,
    remove_common_stopwords,
)


def run_all_tests():
    print("========================================")
    print("   RUNNING ALL NLP301 CORE UNIT TESTS   ")
    print("========================================")

    # Nhóm 1
    assert normalize_sentence_case("   hELLO   wORLD   ") == "Hello world"
    assert remove_digits("Room 101 on floor 2!") == "Room on floor !"
    assert remove_consecutive_chars("bookkeeper") == "bokeper"
    assert remove_consecutive_words("the The dog dog jumps") == "the dog jumps"
    print("[PASS] Nhóm 1: Làm sạch & Chuẩn hóa văn bản")

    # Nhóm 2
    sample = "NLP is fun and nlp is useful"
    assert word_frequency(sample) == {"and": 1, "fun": 1, "is": 2, "nlp": 2, "useful": 1}
    assert term_frequency("Cat cat dog") == ["cat: 0.67", "dog: 0.33"]
    assert jaccard_similarity("apple orange", "orange banana") == 0.33
    assert count_unique_bigrams("a b a b") == 2  # ('a','b'), ('b','a')
    assert word_length_counts("I see dogs") == {1: 1, 3: 1, 4: 1}
    print("[PASS] Nhóm 2: Thống kê tần suất, N-gram & Độ tương đồng")

    # Nhóm 3
    email_text = "Contact dev@fpt.edu.vn and admin@ai.org for support."
    assert extract_emails(email_text) == ["dev@fpt.edu.vn", "admin@ai.org"]

    user_text = "Follow @john and @jane, but remember @john is active!"
    assert extract_usernames(user_text) == ["john", "jane"]

    tag_text = "Stock: $AAPL, $GOOG, and crypto $BTC"
    assert extract_tags(tag_text) == ["$AAPL", "$GOOG", "$BTC"]

    code_text = "Codes: a1 2b #3 item4 xyz99"
    assert extract_alnum_with_digit(code_text) == ["a1", "2b", "item4", "xyz99"]

    job_text = "We need a Senior Data Scientist and a Lead Engineer."
    assert extract_job_titles(job_text) == ["Senior Data Scientist", "Lead Engineer"]
    print("[PASS] Nhóm 3: Trích xuất Pattern với Regex (re)")

    # Nhóm 4
    assert unique_preserve_order([3, 1, 2, 1, 3]) == [3, 1, 2]
    assert extract_keywords("This is a simple test.", ["this", "is", "a"]) == ["simple", "test"]
    p = "Hello world! How are you? I love Python programming. Python is great."
    assert len(search_sentences(p, "Python")) == 2
    assert match_prefix(["Pretest", "predict", "apple", "PREVIEW"], "pre") == ["predict", "Pretest", "PREVIEW"]
    print("[PASS] Nhóm 4: Lọc từ, Khử trùng giữ thứ tự & Tách câu truy vấn")

    # Nhóm 5
    assert is_spam("sale sale sale sale product") is True
    assert is_spam("sale sale sale product") is False
    assert is_same_word_usage("Hello world", "world hello") is True
    assert is_same_word_usage("Hello world", "hello world world") is False
    assert has_repeated_question("Why? How? Why?") is True
    assert has_repeated_question("Why? How? When?") is False
    assert is_isogram("Machine") is True
    assert is_isogram("Success") is False
    assert is_valid_ipv4("192.168.1.1") is True
    assert is_valid_ipv4("256.0.0.1") is False
    assert is_valid_ipv4("192.168.1") is False
    print("[PASS] Nhóm 5: Kiểm tra Logic (True / False)")

    # Nhóm 6
    assert tokenize_wordpunct("can't.") == ["can", "'", "t", "."]
    assert get_top_words_freqdist(["a", "b", "a", "a", "c"], k=2) == ["a", "b"]
    assert extract_personal_pronouns("John is happy. He told his mom. She was elated") == ["He", "She"]
    assert remove_common_stopwords("This is a simple NLP test in 2026!") == ["this", "simple", "nlp", "test"]
    print("[PASS] Nhóm 6: Thay thế tác vụ NLP bằng 100% Python Stdlib")

    print("========================================")
    print("   ALL TESTS PASSED SUCCESSFULLY!       ")
    print("========================================")


if __name__ == "__main__":
    run_all_tests()
