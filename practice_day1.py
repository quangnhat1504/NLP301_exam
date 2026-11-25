"""
NLP301 - THỰC HÀNH NGÀY 1 (PRACTICE DAY 1)
Chế độ Examiner Grill Mode: Tự tay hoàn thiện các hàm bên dưới và chạy test.

Cách chạy:
    python practice_day1.py
"""

# ==============================================================================
# BÀI 1: CHUẨN HÓA KHOẢNG TRẮNG VÀ SENTENCE CASE (Nhóm 1A)
# Yêu cầu:
# - Xóa khoảng trắng thừa ở hai đầu và giữa các từ (chỉ để lại đúng 1 space giữa 2 từ).
# - Viết hoa chữ cái đầu tiên của câu, toàn bộ chữ còn lại viết thường.
# ==============================================================================
def normalize_sentence_case(text: str) -> str:
    res = " ".join(text.lower().split())
    return res.capitalize() if res else ""

# ==============================================================================
# BÀI 2: KHỬ TRÙNG LẶP GIỮ NGUYÊN THỨ TỰ (Nhóm 4A)
# Yêu cầu:
# - Nhận vào một list items (từ, chuỗi...).
# - Trả về list đã loại bỏ các phần tử trùng lặp, nhưng PHẢI GIỮ NGUYÊN THỨ TỰ xuất hiện đầu tiên.
# ==============================================================================
def unique_preserve_order(items: list) -> list:
    res = []
    for item in items: 
        if item not in res: 
            res.append(item)
    return res



# ==============================================================================
# BÀI 3: XÓA KÝ TỰ / TỪ LẶP LIÊN TIẾP (Nhóm 1C & 1D)
# Yêu cầu 3A: Xóa ký tự lặp liên tiếp (case-sensitive)
# Ví dụ: "bookkeeper" -> "bokeper"
# ==============================================================================
def remove_consecutive_chars(text: str) -> str:
    res = []
    for char in text: 
        if not res or char != res[-1] : 
           res.append(char)
    return  "".join(res)
        




# Yêu cầu 3B: Xóa từ lặp liên tiếp (không phân biệt hoa thường khi so sánh, giữ nguyên từ đầu)
# Ví dụ: "the The dog dog jumps" -> "the dog jumps"
def remove_consecutive_words(text: str) -> str:
    res = []
    for word in text.split(): 
        if not res or word.lower() != res[-1].lower() : 
           res.append(word)
    return  " ".join(res)

# ==============================================================================
# BÀI 4: TÍNH TẦN SUẤT TỪ (WORD FREQUENCY) (Nhóm 2A)
# Yêu cầu:
# - Chuyển toàn bộ về chữ thường, bỏ toàn bộ dấu câu (hoặc chỉ lấy alphanumeric tokens).
# - Đếm số lần xuất hiện của từng từ.
# - Trả về một dict được sắp xếp theo thứ tự từ điển A-Z của các từ.
# ==============================================================================
def word_frequency(text: str) -> dict[str, int]:
    import re
    words = re.findall(r'\b[a-z0-9]+\b', text.lower())

    count = {}
    for word in words:
        count[word] = count.get(word,0) + 1
    return dict(sorted(count.items()))


# ==============================================================================
# BÀI 5: TERM FREQUENCY (TF) (Nhóm 2B - Đề SU26)
# Yêu cầu:
# - Chuyển toàn bộ về chữ thường, bỏ dấu câu.
# - Tính TF của từng từ = (số lần từ xuất hiện) / (tổng số từ trong văn bản).
# - Trả về một list các chuỗi có định dạng "<từ>: <giá trị TF làm tròn 2 chữ số thập phân>",
#   sắp xếp theo thứ tự từ điển A-Z.
# - Ví dụ: "Cat cat dog" -> ["cat: 0.67", "dog: 0.33"]
# - Nếu chuỗi rỗng không có từ nào, trả về list rỗng [].
# ==============================================================================
def term_frequency(text: str) -> list[str]:
    import re
    words = re.findall(r'\b[a-z0-9]+\b', text.lower())
    count = {}
    res = []
    for word in words:
        count[word] = count.get(word,0) + 1
    for key, value in count.items(): 
        count[key] = round(value/ len(words),2)
        res.append(f'{key}: {count[key]}')
    return res


# ==============================================================================
# BÀI 6: JACCARD SIMILARITY GIỮA 2 CÂU (Nhóm 2C - Đề SU26)
# Yêu cầu:
# - Nhận vào 2 câu s1 và s2.
# - Tách các từ (chữ thường, bỏ dấu câu) và lấy tập hợp các từ unique của mỗi câu.
# - Tính độ tương đồng Jaccard theo công thức:
#       Jaccard = |A ∩ B| / |A ∪ B|
#   (số từ chung chia cho tổng số từ của cả 2 tập hợp).
# - Kết quả làm tròn 2 chữ số thập phân (dùng hàm round(..., 2)).
# - Nếu cả 2 chuỗi đều rỗng (hợp rỗng), trả về 0.0.
# - Ví dụ: "apple orange" và "orange banana" -> 0.33
# ==============================================================================
def jaccard_similarity(s1: str, s2: str) -> float:
    import re
    if not s1 or not s2: 
        return 0
    s1_nor = re.findall(r'\b[a-z0-9]+\b', s1.lower())
    
    s2_nor = re.findall(r'\b[a-z0-9]+\b', s2.lower())
    set1 = set(s1_nor)
    
    set2= set(s2_nor)
    
    jarccard = round( len(set1 & set2) / len(set1|set2), 2)
    return jarccard
# ==============================================================================
# BÀI 7: ĐẾM SỐ LƯỢNG UNIQUE BIGRAMS (Nhóm 2D - Đề SP26)
# Yêu cầu:
# - Nhận vào một chuỗi text.
# - Chuyển về chữ thường, tách từ bằng .split().
# - Tạo các cặp từ liền kề (bigrams) bằng zip(words, words[1:]).
# - Đếm số lượng cặp bigram KHÔNG TRÙNG LẶP.
# - Trả về một số nguyên (int).
# - Ví dụ: "a b a b" -> các cặp là ('a','b'), ('b','a'), ('a','b') -> số cặp unique là 2.
# ==============================================================================
def count_unique_bigrams(text: str) -> int:
    words = text.lower().split()
    bigrams = list(zip(words,words[1:]))
    return len(set(bigrams))

# ==============================================================================
# BÀI 8: ĐẾM SỐ LƯỢNG TỪ THEO TỪNG ĐỘ DÀI (Nhóm 2E - Đề SU26)
# Yêu cầu:
# - Nhận vào một chuỗi text.
# - Trích xuất các từ (bỏ dấu câu, ví dụ dùng regex \b\w+\b).
# - Đếm xem có bao nhiêu từ có độ dài 1, độ dài 2, độ dài 3...
# - Trả về dict[độ_dài, số_lượng_từ] được sắp xếp theo độ dài tăng dần (key tăng dần).
# - Ví dụ: "I see dogs" -> {1: 1, 3: 1, 4: 1}
# ==============================================================================
def word_length_counts(text: str) -> dict[int, int]:
    import re 
    words = re.findall(r'\b\w+\b', text.lower())
    counts ={}
    for word in words: 
        counts[len(word)] = counts.get(len(word),0) +1 

    return dict(sorted(counts.items()))



# ==============================================================================
# KHU VỰC TEST RUNNER (GIÁM THỊ CHẤM ĐIỂM)
# Chạy file này: python practice_day1.py
# ==============================================================================
if __name__ == "__main__":
    print(">>> ĐANG CHẤM BÀI THỰC HÀNH NGÀY 1 <<<\n")

    # Test Bài 1
    try:
        assert normalize_sentence_case("   tEST   sTRING  wITH   CAPS   ") == "Test string with caps"
        assert normalize_sentence_case("   hello   world   ") == "Hello world"
        print("[PASS] Bài 1: normalize_sentence_case")
    except Exception as e:
        print("[FAIL] Bài 1: normalize_sentence_case ->", e)

    # Test Bài 2
    try:
        sample_words = ['cat', 'dog', 'cat', 'bird', 'dog']
        assert unique_preserve_order(sample_words) == ['cat', 'dog', 'bird']
        print("[PASS] Bài 2: unique_preserve_order")
    except Exception as e:
        print("[FAIL] Bài 2: unique_preserve_order ->", e)

    # Test Bài 3A
    try:
        assert remove_consecutive_chars("bookkeeper") == "bokeper"
        assert remove_consecutive_chars("Mississippi") == "Misisipi"
        print("[PASS] Bài 3A: remove_consecutive_chars")
    except Exception as e:
        print("[FAIL] Bài 3A: remove_consecutive_chars ->", e)

    # Test Bài 3B
    try:
        assert remove_consecutive_words("the The dog dog jumps") == "the dog jumps"
        assert remove_consecutive_words("Hello hello HELLO world") == "Hello world"
        print("[PASS] Bài 3B: remove_consecutive_words")
    except Exception as e:
        print("[FAIL] Bài 3B: remove_consecutive_words ->", e)

    # Test Bài 4
    try:
        sample_text = "NLP is fun and nlp is useful!"
        expected = {"and": 1, "fun": 1, "is": 2, "nlp": 2, "useful": 1}
        assert word_frequency(sample_text) == expected
        print("[PASS] Bài 4: word_frequency")
    except Exception as e:
        print("[FAIL] Bài 4: word_frequency ->", e)

    # Test Bài 5
    try:
        assert term_frequency("Cat cat dog") == ["cat: 0.67", "dog: 0.33"]
        assert term_frequency("") == []
        print("[PASS] Bài 5: term_frequency")
    except Exception as e:
        print("[FAIL] Bài 5: term_frequency ->", e)

    # Test Bài 6
    try:
        assert jaccard_similarity("apple orange", "orange banana") == 0.33
        assert jaccard_similarity("hello world", "hello world") == 1.0
        assert jaccard_similarity("", "") == 0.0
        print("[PASS] Bài 6: jaccard_similarity")
    except Exception as e:
        print("[FAIL] Bài 6: jaccard_similarity ->", e)

    # Test Bài 7
    try:
        assert count_unique_bigrams("a b a b") == 2
        assert count_unique_bigrams("the quick brown fox") == 3
        print("[PASS] Bài 7: count_unique_bigrams")
    except Exception as e:
        print("[FAIL] Bài 7: count_unique_bigrams ->", e)

    # Test Bài 8
    try:
        assert word_length_counts("I see dogs") == {1: 1, 3: 1, 4: 1}
        assert word_length_counts("NLP is fun!") == {2: 1, 3: 2}
        print("[PASS] Bài 8: word_length_counts")
    except Exception as e:
        print("[FAIL] Bài 8: word_length_counts ->", e)

    print("\n>>> HOÀN TẤT KIỂM THỬ <<<")
