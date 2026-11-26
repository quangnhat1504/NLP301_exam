r"""
NLP301 - THỰC HÀNH NGÀY 4 (PRACTICE DAY 4)
Chủ đề: THƯ VIỆN NLTK / SPACY, MẢNG 2 CHIỀU & TỔNG KẾT 4 CHẶNG (Nhóm 6 + Đề SU23/SP24)
Chế độ: Examiner Grill Mode - Tự tay code hoàn thiện các hàm và chạy test.

Cách chạy:
    python practice_day4.py

================================================================================
KIẾN THỨC CỐT LÕI NGÀY 4:
1. NLTK WordPunctTokenizer:
   - from nltk.tokenize import WordPunctTokenizer
   - Tách mọi từ và mọi dấu câu (kể cả dấu ') thành token riêng.
2. NLTK FreqDist:
   - from nltk import FreqDist
   - fdist = FreqDist(words) -> fdist.most_common() sắp xếp giảm dần theo tần suất.
3. NLTK Stopwords:
   - from nltk.corpus import stopwords
   - stop_set = set(stopwords.words('english'))
4. spaCy POS Tagging (Cài đặt nếu máy chưa có: pip install spacy && python -m spacy download en_core_web_sm):
   - nlp = spacy.load("en_core_web_sm")
   - doc = nlp(text)
   - Lọc danh từ: token.pos_ in ("NOUN", "PROPN")
5. Mảng 2 chiều các set (word_vowels[l][v]):
   - TUYỆT ĐỐI KHÔNG dùng [[set()] * cols] * rows (lỗi tham chiếu chung 1 set).
   - PHẢI dùng: [[set() for _ in range(cols)] for _ in range(rows)]
================================================================================
"""

import re
from nltk.tokenize import WordPunctTokenizer
# ==============================================================================
# BÀI 1: TÁCH DẤU CÂU THÀNH TOKEN RIÊNG VỚI NLTK (Nhóm 6A - Đề SU23 Q2)
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Sử dụng `WordPunctTokenizer` của `nltk.tokenize` để tách từ và toàn bộ dấu câu
#   thành các token độc lập.
# - Trả về: list[str].
# - Ví dụ: "Reset your password if you just can't remember your old one."
#          -> ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']
# ==============================================================================
def tokenize_wordpunct(text: str) -> list[str]:
    return WordPunctTokenizer().tokenize(text)



# ==============================================================================
# BÀI 2: LỌC TỪ NGẮN & SẮP XẾP GIẢM DẦN BẰNG NLTK FREQDIST (Nhóm 6B - Đề SU23 Q3)
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Tách lấy các từ (bỏ dấu câu bằng regex r'\b\w+\b', giữ nguyên hoa/thường gốc).
# - Chỉ giữ lại các từ có độ dài NHỎ HƠN 4 ký tự (len(w) < 4).
# - Dùng `FreqDist` (từ `nltk`) để đếm tần suất và trả về danh sách các từ
#   sắp xếp theo thứ tự TẦN SUẤT GIẢM DẦN (gợi ý: dùng .most_common()).
# - Ví dụ: "a a a is is on hello world"
#          -> ['a', 'is', 'on']
# ==============================================================================
def short_words_by_freqdist(text: str) -> list[str]:
    from nltk import FreqDist
    patterns = r'\b\w+\b'
    words = re.findall(patterns, text)
    

    short_words = [w for w in words if len(w) < 4]
    return [w for w,_ in FreqDist(short_words).most_common()]


# ==============================================================================
# BÀI 3: TRÍCH XUẤT DANH TỪ BẰNG SPACY (Nhóm 6C - Đề SP24 Q2)
# Yêu cầu:
# - Nhận vào một chuỗi `text` và tên model (mặc định "en_core_web_sm").
# - Dùng `spacy.load(model)` phân tích chuỗi thành `doc`.
# - Trích xuất toàn bộ các danh từ, bao gồm cả danh từ chung (NOUN) và danh từ riêng (PROPN).
# - Trả về list[str] chứa `token.text` theo đúng thứ tự xuất hiện.
# - Ví dụ: "James works at Microsoft. She lives in Manchester and likes to play the flute."
#          -> ['James', 'Microsoft', 'Manchester', 'flute']
# - Lưu ý: Nếu máy chưa cài `spacy` / `en_core_web_sm`, test runner sẽ tự đánh dấu [SKIP].
# ==============================================================================
def extract_nouns_spacy(text: str, model: str = "en_core_web_sm") -> list[str]:
    import spacy
    nlp = spacy.load(model)
    doc = nlp(text)
    return [token.text for token in doc if token.pos_ in ("NOUN", "PROPN")]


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
# - Bẫy cần tránh: KHÔNG dùng `[[set()] * cols] * rows` vì các ô sẽ bị dính tham chiếu!
# - Ví dụ: words = ["cat", "dog", "code", "array"]
#     + "cat", "dog": l=3, v=1 -> word_vowels[3][1] == {'cat', 'dog'}
#     + "code":       l=4, v=2 -> word_vowels[4][2] == {'code'}
#     + "array":      l=5, v=2 -> word_vowels[5][2] == {'array'}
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
# Yêu cầu:
# - Nhận vào 2 danh sách chuỗi: `text_words` và `vocab_words`.
# - Trả về danh sách các từ xuất hiện TRONG CẢ HAI danh sách (không trùng lặp),
#   được sắp xếp tăng dần theo bảng chữ cái A-Z (sorted).
# - Ví dụ: text_words  = ['a', 'text', 'and', 'a', 'vocabulary']
#          vocab_words = ['a', 'vocabulary']
#          -> ['a', 'vocabulary']
# ==============================================================================
def shared_vocabulary(text_words: list[str], vocab_words: list[str]) -> list[str]:
    return sorted(set(text_words) & set(vocab_words))


# ==============================================================================
# BÀI 6: TÍNH TỶ LỆ PHẦN TRĂM XUẤT HIỆN CỦA TỪ (Đề SU23 Q1 - Rà soát)
# Yêu cầu:
# - Nhận vào một từ `word` và một đoạn văn bản `text`.
# - Tách các từ trong `text` (bỏ dấu câu bằng r'\b\w+\b', chuyển về chữ thường).
# - Tính phần trăm số lần xuất hiện của `word` (không phân biệt hoa/thường) trên tổng số từ:
#       percent = (count / total) * 100
# - Làm tròn kết quả 2 chữ số thập phân bằng `round(..., 2)`.
# - Nếu `text` không có từ nào, trả về `0.0`.
# - Ví dụ: word = "nlp", text = "NLP is fun and nlp rocks!" -> 2 / 6 * 100 -> 33.33
# ==============================================================================
def word_percentage(word: str, text: str) -> float:
    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        return 0.0
    return round(words.count(word.lower()) / len(words) * 100, 2)
    
    


# ==============================================================================
# BÀI 7: LỌC STOPWORDS BẰNG THƯ VIỆN NLTK (Kết hợp Ngày 1 + Ngày 2 + Ngày 4)
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Dùng `from nltk.corpus import stopwords` để lấy tập stopwords tiếng Anh:
#       `stop_set = set(stopwords.words('english'))`
# - Trích xuất các từ chỉ gồm chữ cái (bỏ dấu câu và số bằng r'\b[a-z]+\b') trên `text.lower()`.
# - Loại bỏ toàn bộ các từ nằm trong `stop_set` và giữ nguyên thứ tự xuất hiện.
# - Ví dụ: "This is a simple NLP test in 2026!"
#          -> ['simple', 'nlp', 'test']
# ==============================================================================
def remove_stopwords_nltk(text: str) -> list[str]:
    from nltk.corpus import stopwords
    stop_set = set(stopwords.words('english'))
    patterns = r'\b[a-z]+\b'
    words = re.findall(patterns, text.lower())
    return [w for w in words if w not in stop_set]


# ==============================================================================
# BÀI 8: TỔNG KẾT 4 CHẶNG - MINI PE PIPELINE (Không nhìn tài liệu cũ!)
# Yêu cầu:
# - Nhận vào một đoạn văn bản hỗn hợp `paragraph`.
# - Thực hiện chuỗi xử lý 3 bước:
#     1. Tách đoạn văn thành các câu riêng biệt kết thúc bằng '.', '?', hoặc '!'.
#     2. Khử các câu bị trùng lặp (khi so sánh trùng lặp thì .strip().lower(),
#        nhưng vẫn giữ nguyên thứ tự xuất hiện đầu tiên).
#     3. Với mỗi câu giữ lại: xóa toàn bộ chữ số (0-9), gộp nhiều khoảng trắng liên tiếp
#        thành 1 dấu cách duy nhất và .strip() hai đầu (bỏ câu rỗng nếu có).
# - Trả về: list[str] các câu sạch cuối cùng.
# - Ví dụ: "Room 101 is ready!   Room 101 is ready! Call 911 now."
#          -> ['Room is ready!', 'Call now.']
# ==============================================================================
def mini_pe_pipeline(paragraph: str) -> list[str]:
    sentences = [s.strip() for s in re.findall(r'[^.!?]+[.!?]?', paragraph) if s.strip()]
    seen = set()
    result = []
    for s in sentences:
        key = s.lower()
        if key not in seen:
            seen.add(key)
            cleaned = re.sub(r'\s+', ' ', re.sub(r'\d+', '', s)).strip()
            if cleaned:
                result.append(cleaned)
    return result
    

# ==============================================================================
# KHU VỰC TEST RUNNER (GIÁM THỊ CHẤM ĐIỂM)
# Chạy file này: python practice_day4.py
# ==============================================================================
if __name__ == "__main__":
    print(">>> ĐANG CHẤM BÀI THỰC HÀNH NGÀY 4 (NLTK / SPACY & TỔNG KẾT) <<<\n")

    # Test Bài 1: tokenize_wordpunct
    try:
        s1 = "Reset your password if you just can't remember your old one."
        expected1 = ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']
        assert tokenize_wordpunct(s1) == expected1
        print("[PASS] Bài 1: tokenize_wordpunct")
    except Exception as e:
        print("[FAIL] Bài 1: tokenize_wordpunct ->", e)

    # Test Bài 2: short_words_by_freqdist
    try:
        assert short_words_by_freqdist("a a a is is on hello world") == ['a', 'is', 'on']
        assert short_words_by_freqdist("Python programming language") == []
        print("[PASS] Bài 2: short_words_by_freqdist")
    except Exception as e:
        print("[FAIL] Bài 2: short_words_by_freqdist ->", e)

    # Test Bài 3: extract_nouns_spacy
    try:
        s3 = "James works at Microsoft. She lives in Manchester and likes to play the flute."
        res3 = extract_nouns_spacy(s3)
        assert res3 == ['James', 'Microsoft', 'Manchester', 'flute']
        print("[PASS] Bài 3: extract_nouns_spacy")
    except (ImportError, OSError) as e:
        print("[SKIP] Bài 3: extract_nouns_spacy (Thiếu môi trường spaCy/en_core_web_sm) ->", e)
    except Exception as e:
        print("[FAIL] Bài 3: extract_nouns_spacy ->", e)

    # Test Bài 4: group_word_vowels
    try:
        wv = group_word_vowels(["cat", "dog", "code", "array"])
        assert wv[3][1] == {'cat', 'dog'}
        assert wv[4][2] == {'code'}
        assert wv[5][2] == {'array'}
        assert wv[0][0] == set()  # Kiểm tra không bị dính tham chiếu shallow copy
        assert group_word_vowels([]) == []
        print("[PASS] Bài 4: group_word_vowels")
    except Exception as e:
        print("[FAIL] Bài 4: group_word_vowels ->", e)

    # Test Bài 5: shared_vocabulary
    try:
        assert shared_vocabulary(['a', 'text', 'and', 'a', 'vocabulary'], ['a', 'vocabulary']) == ['a', 'vocabulary']
        assert shared_vocabulary(['nlp', 'ai'], ['java', 'c']) == []
        print("[PASS] Bài 5: shared_vocabulary")
    except Exception as e:
        print("[FAIL] Bài 5: shared_vocabulary ->", e)

    # Test Bài 6: word_percentage
    try:
        assert word_percentage("nlp", "NLP is fun and nlp rocks!") == 33.33
        assert word_percentage("NLP", "NLP is fun and nlp rocks!") == 33.33
        assert word_percentage("python", "") == 0.0
        assert word_percentage("python", "   !!!  ") == 0.0
        print("[PASS] Bài 6: word_percentage")
    except Exception as e:
        print("[FAIL] Bài 6: word_percentage ->", e)

    # Test Bài 7: remove_stopwords_nltk
    try:
        assert remove_stopwords_nltk("This is a simple NLP test in 2026!") == ['simple', 'nlp', 'test']
        assert remove_stopwords_nltk("the and is at") == []
        print("[PASS] Bài 7: remove_stopwords_nltk")
    except Exception as e:
        print("[FAIL] Bài 7: remove_stopwords_nltk ->", e)

    # Test Bài 8: mini_pe_pipeline
    try:
        p8 = "Room 101 is ready!   Room 101 is ready! Call 911 now."
        assert mini_pe_pipeline(p8) == ['Room is ready!', 'Call now.']
        assert mini_pe_pipeline("Room101 is ready! room101 is ready! Error404.") == ['Room is ready!', 'Error.']
        assert mini_pe_pipeline("   ") == []
        print("[PASS] Bài 8: mini_pe_pipeline")
    except Exception as e:
        print("[FAIL] Bài 8: mini_pe_pipeline ->", e)

    print("\n>>> HOÀN TẤT KIỂM THỬ NGÀY 4 <<<")
