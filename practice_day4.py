r"""
NLP301 - THỰC HÀNH NGÀY 4 (PRACTICE DAY 4 - 100% PYTHON STDLIB)
Chủ đề: THAY THẾ TÁC VỤ NLP BẰNG STDLIB, MẢNG 2 CHIỀU & TỔNG KẾT 4 CHẶNG
Chế độ: Examiner Grill Mode - 100% Python Standard Library (0 third-party imports).

Cách chạy:
    python practice_day4.py

================================================================================
KIẾN THỨC CỐT LÕI NGÀY 4 (CHUẨN PHÒNG THI STDLIB-ONLY):
1. Tách từ & dấu câu thành token riêng (thay WordPunctTokenizer):
   - re.findall(r"\w+|[^\w\s]+", text)
2. Đếm tần suất & lấy top giảm dần (thay NLTK FreqDist):
   - Counter(words).most_common()
3. Lọc Stopwords tiếng Anh phổ biến (thay nltk.corpus.stopwords):
   - Dùng tập COMMON_STOPWORDS (set) + re.findall(r"\b[a-z]+\b", text.lower())
4. Trích xuất đại từ nhân xưng (thay spaCy PRON/PRP):
   - re.findall(r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b", text, flags=re.IGNORECASE)
5. Mảng 2 chiều các set (word_vowels[l][v]):
   - TUYỆT ĐỐI KHÔNG dùng [[set()] * cols] * rows (lỗi tham chiếu chung 1 set).
   - PHẢI dùng: [[set() for _ in range(cols)] for _ in range(rows)]
================================================================================
"""

import re
from collections import Counter


COMMON_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "he", "in", "is", "it", "its", "of", "on", "that", "the",
    "this", "to", "was", "were", "will", "with",
}


# ==============================================================================
# BÀI 1: TÁCH DẤU CÂU THÀNH TOKEN RIÊNG BẰNG REGEX STDLIB
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Tách từ và toàn bộ dấu câu thành các token độc lập bằng `re` (không dùng NLTK).
# - Trả về: list[str].
# - Ví dụ: "Reset your password if you just can't remember your old one."
#          -> ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']
# ==============================================================================
def tokenize_wordpunct(text: str) -> list[str]:
    return re.findall(r"\w+|[^\w\s]+", text)


# ==============================================================================
# BÀI 2: LỌC TỪ NGẮN & SẮP XẾP GIẢM DẦN BẰNG COUNTER
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Tách lấy các từ (bỏ dấu câu bằng regex r'\b\w+\b', giữ nguyên hoa/thường gốc).
# - Chỉ giữ lại các từ có độ dài NHỎ HƠN 4 ký tự (len(w) < 4).
# - Dùng `Counter` để đếm tần suất và trả về danh sách các từ
#   sắp xếp theo thứ tự TẦN SUẤT GIẢM DẦN.
# - Ví dụ: "a a a is is on hello world" -> ['a', 'is', 'on']
# ==============================================================================
def short_words_by_freq(text: str) -> list[str]:
    words = re.findall(r"\b\w+\b", text)
    short_words = [w for w in words if len(w) < 4]
    return [w for w, _ in Counter(short_words).most_common()]


# ==============================================================================
# BÀI 3: TRÍCH XUẤT ĐẠI TỪ NHÂN XƯNG BẰNG REGEX STDLIB (MẪU PDF Q4)
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Trích xuất toàn bộ đại từ nhân xưng (I, you, he, she, it, we, they, me, him, us, them),
#   loại bỏ các từ sở hữu như "his", "my", "your".
# - Trả về list[str] theo đúng thứ tự xuất hiện (giữ nguyên hoa/thường gốc).
# - Ví dụ: "John is happy. He told his mom. She was elated" -> ['He', 'She']
# ==============================================================================
def extract_personal_pronouns(text: str) -> list[str]:
    return re.findall(
        r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b",
        text,
        flags=re.IGNORECASE,
    )


# ==============================================================================
# BÀI 4: MẢNG 2 CHIỀU WORD_VOWELS[l][v] (Đề SP24 Q4)
# Yêu cầu:
# - Nhận vào một danh sách từ `words: list[str]`.
# - Khởi tạo mảng 2 chiều các `set` đặt tên `word_vowels`, sao cho mỗi phần tử
#   `word_vowels[l][v]` lưu tập hợp các từ có:
#     + `l`: độ dài của từ (`len(word)`)
#     + `v`: số lượng nguyên âm (`a, e, i, o, u` - không phân biệt hoa thường) trong từ đó.
# - Kích thước mảng: số hàng = (độ dài từ lớn nhất + 1), số cột = (số nguyên âm lớn nhất + 1).
#   Nếu `words` rỗng, trả về `[]`.
# ==============================================================================
def group_word_vowels(words: list[str]) -> list[list[set[str]]]:
    if not words:
        return []
    vowels = set("aeiou")
    items = []
    max_l, max_v = 0, 0
    for w in words:
        l = len(w)
        v = sum(1 for ch in w.lower() if ch in vowels)
        max_l = max(max_l, l)
        max_v = max(max_v, v)
        items.append((l, v, w))
    word_vowels = [[set() for _ in range(max_v + 1)] for _ in range(max_l + 1)]
    for l, v, w in items:
        word_vowels[l][v].add(w)
    return word_vowels


# ==============================================================================
# BÀI 5: TÌM GIAO TẬP TỪ VỰNG (Đề SP24 Q3)
# ==============================================================================
def shared_vocabulary(text_words: list[str], vocab_words: list[str]) -> list[str]:
    return sorted(set(text_words) & set(vocab_words))


# ==============================================================================
# BÀI 6: TÍNH TỶ LỆ PHẦN TRĂM XUẤT HIỆN CỦA TỪ (Đề SU23 Q1)
# ==============================================================================
def word_percentage(word: str, text: str) -> float:
    words = re.findall(r"\b\w+\b", text.lower())
    if not words:
        return 0.0
    return round(words.count(word.lower()) / len(words) * 100, 2)


# ==============================================================================
# BÀI 7: LỌC STOPWORDS BẰNG PYTHON STDLIB
# Yêu cầu:
# - Nhận vào một chuỗi `text` và tùy chọn tập `stopwords` (mặc định dùng COMMON_STOPWORDS).
# - Trích xuất các từ chỉ gồm chữ cái (bỏ dấu câu và số bằng r'\b[a-z]+\b') trên `text.lower()`.
# - Loại bỏ toàn bộ các từ nằm trong tập stopwords và giữ nguyên thứ tự xuất hiện.
# - Ví dụ: "This is a simple NLP test in 2026!" -> ['simple', 'nlp', 'test']
# ==============================================================================
def remove_stopwords(text: str, stopwords: set[str] | None = None) -> list[str]:
    stop_set = {s.lower() for s in (stopwords or COMMON_STOPWORDS)}
    words = re.findall(r"\b[a-z]+\b", text.lower())
    return [w for w in words if w not in stop_set]


# ==============================================================================
# BÀI 8: TỔNG KẾT 4 CHẶNG - MINI PE PIPELINE
# ==============================================================================
def mini_pe_pipeline(paragraph: str) -> list[str]:
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    seen = set()
    result = []
    for s in sentences:
        key = s.lower()
        if key not in seen:
            seen.add(key)
            cleaned = re.sub(r"\s+", " ", re.sub(r"\d+", "", s)).strip()
            if cleaned:
                result.append(cleaned)
    return result


# ==============================================================================
# KHU VỰC TEST RUNNER (GIÁM THỊ CHẤM ĐIỂM)
# Chạy file này: python practice_day4.py
# ==============================================================================
if __name__ == "__main__":
    print(">>> ĐANG CHẤM BÀI THỰC HÀNH NGÀY 4 (100% STDLIB & TỔNG KẾT) <<<\n")

    # Test Bài 1: tokenize_wordpunct
    s1 = "Reset your password if you just can't remember your old one."
    expected1 = ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']
    assert tokenize_wordpunct(s1) == expected1
    print("[PASS] Bài 1: tokenize_wordpunct")

    # Test Bài 2: short_words_by_freq
    assert short_words_by_freq("a a a is is on hello world") == ['a', 'is', 'on']
    assert short_words_by_freq("Python programming language") == []
    print("[PASS] Bài 2: short_words_by_freq")

    # Test Bài 3: extract_personal_pronouns
    s3 = "John is happy finally. He had landed his dream job finally. He told his mom. She was elated"
    assert extract_personal_pronouns(s3) == ['He', 'He', 'She']
    print("[PASS] Bài 3: extract_personal_pronouns")

    # Test Bài 4: group_word_vowels
    wv = group_word_vowels(["cat", "dog", "code", "array"])
    assert wv[3][1] == {'cat', 'dog'}
    assert wv[4][2] == {'code'}
    assert wv[5][2] == {'array'}
    assert wv[0][0] == set()
    assert group_word_vowels([]) == []
    print("[PASS] Bài 4: group_word_vowels")

    # Test Bài 5: shared_vocabulary
    assert shared_vocabulary(['a', 'text', 'and', 'a', 'vocabulary'], ['a', 'vocabulary']) == ['a', 'vocabulary']
    assert shared_vocabulary(['nlp', 'ai'], ['java', 'c']) == []
    print("[PASS] Bài 5: shared_vocabulary")

    # Test Bài 6: word_percentage
    assert word_percentage("nlp", "NLP is fun and nlp rocks!") == 33.33
    assert word_percentage("NLP", "NLP is fun and nlp rocks!") == 33.33
    assert word_percentage("python", "") == 0.0
    assert word_percentage("python", "   !!!  ") == 0.0
    print("[PASS] Bài 6: word_percentage")

    # Test Bài 7: remove_stopwords
    assert remove_stopwords("This is a simple NLP test in 2026!") == ['simple', 'nlp', 'test']
    assert remove_stopwords("the and is at") == []
    print("[PASS] Bài 7: remove_stopwords")

    # Test Bài 8: mini_pe_pipeline
    p8 = "Room 101 is ready!   Room 101 is ready! Call 911 now."
    assert mini_pe_pipeline(p8) == ['Room is ready!', 'Call now.']
    assert mini_pe_pipeline("Room101 is ready! room101 is ready! Error404.") == ['Room is ready!', 'Error.']
    assert mini_pe_pipeline("   ") == []
    print("[PASS] Bài 8: mini_pe_pipeline")

    print("\n>>> HOÀN TẤT KIỂM THỬ NGÀY 4 (100% STDLIB) <<<")
