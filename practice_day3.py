r"""
NLP301 - THỰC HÀNH NGÀY 3 (PRACTICE DAY 3)
Chủ đề: KIỂM TRA LOGIC (TRUE / FALSE) & TƯ DUY EDGE CASES (Nhóm 5 & Nhóm 4B)
Chế độ: Examiner Grill Mode - Tự tay hoàn thiện các hàm và chạy test.

Cách chạy:
    python practice_day3.py

================================================================================
4 KHUÔN MẪU KIỂM TRA LOGIC CỐT LÕI CẦN GHI NHỚ:
1. Ngưỡng lặp (Threshold):
   - Counter(words).values() kết hợp any(c > N for c in ...)
2. So sánh phân phối tần suất:
   - Counter(w1) == Counter(w2)
3. Kiểm tra độ duy nhất (Uniqueness check):
   - len(items) == len(set(items))  -> True nếu không có phần tử nào lặp lại
4. Validate cấu trúc và miền giá trị số:
   - Tách chuỗi theo ký tự phân cách -> Kiểm tra số lượng phần tử -> 
     Kiểm tra .isdigit() -> Ép kiểu int và kiểm tra khoảng min <= val <= max
================================================================================
"""

import re
from collections import Counter


# ==============================================================================
# BÀI 1: PHÁT HIỆN TWEET SPAM THEO NGƯỠNG LẶP (Nhóm 5A - Đề SP26)
# Yêu cầu:
# - Nhận vào một chuỗi `tweet`.
# - Một tweet bị coi là spam nếu có BẤT KỲ từ nào xuất hiện NHIỀU HƠN 3 LẦN (> 3).
# - Bỏ qua sự khác biệt chữ hoa/thường (case-insensitive).
# - Bỏ qua dấu câu (tách lấy các từ chữ/số \b\w+\b).
# - Trả về `True` nếu là spam, ngược lại trả về `False`.
# - Ví dụ: "Buy now buy now buy now buy now amazing deal" -> True (từ "buy" và "now" đều xuất hiện 4 lần)
#          "I love learning natural language processing" -> False
# ==============================================================================
def is_spam(tweet: str) -> bool:
    patterns = r'\b\w+\b'

    words = re.findall(patterns, tweet.lower())
    return any(c > 3 for c in Counter(words).values())


# ==============================================================================
# BÀI 2: KIỂM TRA 2 CÂU CÙNG TẦN SUẤT SỬ DỤNG TỪ (Nhóm 5B - Đề SP26)
# Yêu cầu:
# - Nhận vào 2 câu `s1` và `s2`.
# - Kiểm tra xem 2 câu có sử dụng CHÍNH XÁC cùng tập hợp từ với số lần xuất hiện 
#   như nhau hay không (không quan tâm đến thứ tự từ).
# - Bỏ qua sự khác biệt chữ hoa/thường.
# - Bỏ qua dấu câu (trích xuất từ bằng \b\w+\b).
# - Trả về `True` nếu hoàn toàn khớp nhau về từ và tần suất, ngược lại `False`.
# - Ví dụ: s1 = "NLP is fun", s2 = "fun is nlp" -> True
#          s1 = "Hello world", s2 = "hello world world" -> False
# ==============================================================================
def is_same_word_usage(s1: str, s2: str) -> bool:
    patterns = r'\b\w+\b'

    return Counter(re.findall(patterns,s1.lower())) == Counter(re.findall(patterns, s2.lower()))


# ==============================================================================
# BÀI 3: PHÁT HIỆN CÂU HỎI LẶP LẠI (Nhóm 5C - Đề SP26)
# Yêu cầu:
# - Nhận vào một chuỗi văn bản `text`.
# - Trích xuất tất cả các câu hỏi (được kết thúc bằng dấu '?').
# - Kiểm tra xem có câu hỏi nào bị LẶP LẠI hay không (không phân biệt hoa thường).
# - Trả về `True` nếu có câu hỏi lặp, ngược lại `False`.
# - Lưu ý Edge case: Nếu văn bản không có câu hỏi nào, hoặc chỉ có 1 câu hỏi -> False.
# - Ví dụ: "Why? How? Why?" -> True (câu hỏi "why?" bị lặp)
#          "Why are you late? Where are you going?" -> False
# ==============================================================================
def has_repeated_question(text: str) :
    question = [q.strip().lower() for q in re.findall(r'[^.?!]+\?',text)]
    return len(question) != len(set(question))
    




# ==============================================================================
# BÀI 4: KIỂM TRA CHUỖI ISOGRAM (Nhóm 5D - Đề FA25)
# Yêu cầu:
# - Một chuỗi được gọi là Isogram nếu KHÔNG CÓ chữ cái nào bị lặp lại.
# - Không phân biệt chữ hoa và chữ thường (ví dụ 'A' và 'a' tính là trùng lặp).
# - BỎ QUA tất cả các ký tự không phải chữ cái (khoảng trắng, dấu câu, số...).
# - Chuỗi rỗng được tính là Isogram hợp lệ -> True.
# - Trả về `True` nếu là Isogram, ngược lại `False`.
# - Ví dụ: "Machine" -> True
#          "Language" -> False (chữ 'a' xuất hiện 2 lần)
#          "Six-year-old" -> True (chỉ tính chữ cái: s, i, x, y, e, a, r, o, l, d)
# ==============================================================================
def is_isogram(sentence: str) -> bool:
    letter = [ch.lower() for ch in sentence if ch.isalpha()]
    return len(letter) == len(set(letter))


# ==============================================================================
# BÀI 5: KIỂM TRA ĐỊA CHỈ IPV4 HỢP LỆ (Nhóm 5E - Đề SU26)
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Kiểm tra xem chuỗi có phải là một địa chỉ IPv4 hợp lệ hay không:
#     1. Chuỗi phải gồm đúng 4 phần, phân cách bởi đúng 3 dấu chấm '.'.
#     2. Mỗi phần phải là một chuỗi chữ số nguyên hợp lệ (.isdigit()).
#     3. Giá trị nguyên của mỗi phần phải nằm trong đoạn từ 0 đến 255 (0 <= val <= 255).
# - Trả về `True` nếu hợp lệ, ngược lại `False`.
# - Lưu ý Edge case: Chuỗi có dấu cách thừa, số âm, chứa chữ cái, thừa/thiếu phần -> False.
# - Ví dụ: "192.168.1.1" -> True
#          "256.0.0.1" -> False (256 > 255)
#          "192.168.1" -> False (chỉ có 3 phần)
# ==============================================================================
def is_valid_ipv4(text: str) -> bool:

    # ipv4_split = text.split('.')
    # if len(ipv4_split) == 4: 
    #     for i in ipv4_split: 
    #         if not i.isdigit() or not 0<= int(i) <= 255:
    #             return False
    #     return True
    # else: 
    #     return False
    parts = text.strip().split('.')
    return len(parts) ==4 and all(c.isdigit() and 0<= int(c) <= 255 for c in parts) 
                


# ==============================================================================
# BÀI 6: LOẠI BỎ STOPWORDS CỐ ĐỊNH & GIỮ NGUYÊN THỨ TỰ (Nhóm 4B - Đề SP26)
# Yêu cầu:
# - Nhận vào một câu `sentence` và danh sách các từ dừng `stopwords`.
# - Chuyển toàn bộ câu về chữ thường.
# - Xóa các dấu câu cơ bản: dấu chấm (.), phẩy (,), chấm than (!), chấm hỏi (?).
# - Tách các từ trong câu bằng khoảng trắng (.split()).
# - Loại bỏ các từ có trong `stopwords` (Nên dùng set(stopwords) để tra cứu O(1)).
# - Trả về danh sách các từ còn lại theo ĐÚNG THỨ TỰ xuất hiện ban đầu.
# - Ví dụ: sentence = "This is a simple test, and it is great!"
#          stopwords = ['this', 'is', 'a', 'and', 'it']
#          -> ['simple', 'test', 'great']
# ==============================================================================
def extract_keywords(sentence: str, stopwords: list[str]) -> list[str]:
    patterns = r'\b\w+\b'
    words = re.findall(patterns, sentence.lower())
    return [w.strip() for w in words if w not in set(stopwords)]


# ==============================================================================
# BÀI 7: XÓA TOÀN BỘ CHỮ SỐ & CHUẨN HÓA KHOẢNG TRẮNG (Nhóm 1B - Đề SP26)
# Yêu cầu:
# - Nhận vào một chuỗi `text`.
# - Xóa toàn bộ các chữ số (0-9) xuất hiện trong chuỗi.
# - Sau khi xóa số, thay thế nhiều khoảng trắng liên tiếp bằng đúng 1 khoảng trắng duy nhất.
# - Xóa khoảng trắng thừa ở 2 đầu chuỗi (.strip()).
# - Ví dụ: "Room 101 on floor 2!" -> "Room on floor !"
#          "Model   2026   NLP"   -> "Model NLP"
# ==============================================================================
def remove_digits(text: str) -> str:
    pattern = r'\b[^0-9]+'
    words = re.findall(pattern, text)
    return " ".join([w.strip() for w in words if w])


# ==============================================================================
# BÀI 8: THỬ THÁCH EDGE CASES TỔNG HỢP: ĐẾM SỐ TỪ THỰC THỰC SỰ HỢP LỆ
# Yêu cầu:
# - Một token được coi là "từ hợp lệ" nếu nó CHỈ CHỨA CÁC CHỮ CÁI TIẾNG ANH (a-z, A-Z).
# - Các token chứa chữ số (vd: 'abc2', '999'), chứa ký tự đặc biệt (vd: 'item#4', 'hello@')
#   đều KHÔNG được tính là từ hợp lệ.
# - Nhận vào một chuỗi `text` gồm các token cách nhau bởi khoảng trắng.
# - Đếm TỔNG SỐ LƯỢNG các từ hợp lệ (đếm mọi lần xuất hiện, không phân biệt unique).
# - Trả về số nguyên `int`.
# - Edge cases: chuỗi rỗng "", chuỗi toàn khoảng trắng "   ", chuỗi chỉ có số và ký tự lạ -> trả về 0.
# - Ví dụ: "Natural Language Processing in 2026 with item#4 and python!"
#          Các token hợp lệ: 'Natural', 'Language', 'Processing', 'in', 'with', 'and'
#          -> Trả về: 6
#          (Lưu ý: 'python!' dính dấu '!' nên không hợp lệ nếu xét token thuần; '2026' và 'item#4' bị loại)
# ==============================================================================
def count_valid_words(text: str) -> int:
    if not text: 
        return  0 
    split_word = text.split()
    return len([w for w in split_word if w.isalpha()])
            


# ==============================================================================
# KHU VỰC TEST RUNNER (GIÁM THỊ CHẤM ĐIỂM)
# Chạy file này: python practice_day3.py
# ==============================================================================
if __name__ == "__main__":
    print(">>> ĐANG CHẤM BÀI THỰC HÀNH NGÀY 3 (LOGIC & EDGE CASES) <<<\n")

    # Test Bài 1: is_spam
    try:
        assert is_spam("Buy now buy now buy now buy now amazing deal") is True
        assert is_spam("Sale sale sale product") is False
        assert is_spam("") is False
        assert is_spam("apple. apple, apple! apple?") is True
        print("[PASS] Bài 1: is_spam")
    except Exception as e:
        print("[FAIL] Bài 1: is_spam ->", e)

    # Test Bài 2: is_same_word_usage
    try:
        assert is_same_word_usage("NLP is fun", "fun is nlp") is True
        assert is_same_word_usage("Hello world", "hello world world") is False
        assert is_same_word_usage("AI, Machine Learning!", "machine learning ai") is True
        assert is_same_word_usage("", "") is True
        print("[PASS] Bài 2: is_same_word_usage")
    except Exception as e:
        print("[FAIL] Bài 2: is_same_word_usage ->", e)

    # Test Bài 3: has_repeated_question
    try:
        assert has_repeated_question("Why? How? Why?") is True
        assert has_repeated_question("Why? How? When?") is False
        assert has_repeated_question("Are you ready? ARE YOU READY?") is True
        assert has_repeated_question("Just a statement without questions.") is False
        assert has_repeated_question("Is this unique?") is False
        print("[PASS] Bài 3: has_repeated_question")
    except Exception as e:
        print("[FAIL] Bài 3: has_repeated_question ->", e)

    # Test Bài 4: is_isogram
    try:
        assert is_isogram("Machine") is True
        assert is_isogram("Language") is False
        assert is_isogram("Six-year-old") is True
        assert is_isogram("") is True
        assert is_isogram("Alphabet") is False  # 'a' xuất hiện 2 lần
        print("[PASS] Bài 4: is_isogram")
    except Exception as e:
        print("[FAIL] Bài 4: is_isogram ->", e)

    # Test Bài 5: is_valid_ipv4
    try:
        assert is_valid_ipv4("192.168.1.1") is True
        assert is_valid_ipv4("0.0.0.0") is True
        assert is_valid_ipv4("255.255.255.255") is True
        assert is_valid_ipv4("256.0.0.1") is False
        assert is_valid_ipv4("192.168.1") is False
        assert is_valid_ipv4("192.168.1.1.1") is False
        assert is_valid_ipv4("192.168.1.a") is False
        assert is_valid_ipv4("192.168.1.-5") is False
        assert is_valid_ipv4("   ") is False
        print("[PASS] Bài 5: is_valid_ipv4")
    except Exception as e:
        print("[FAIL] Bài 5: is_valid_ipv4 ->", e)

    # Test Bài 6: extract_keywords
    try:
        sent = "This is a simple test, and it is great!"
        stops = ['this', 'is', 'a', 'and', 'it']
        assert extract_keywords(sent, stops) == ['simple', 'test', 'great']
        assert extract_keywords("Just words", []) == ['just', 'words']
        print("[PASS] Bài 6: extract_keywords")
    except Exception as e:
        print("[FAIL] Bài 6: extract_keywords ->", e)

    # Test Bài 7: remove_digits
    try:
        assert remove_digits("Room 101 on floor 2!") == "Room on floor !"
        assert remove_digits("Model   2026   NLP") == "Model NLP"
        assert remove_digits("12345 6789") == ""
        print("[PASS] Bài 7: remove_digits")
    except Exception as e:
        print("[FAIL] Bài 7: remove_digits ->", e)

    # Test Bài 8: count_valid_words
    try:
        sample = "Natural Language Processing in 2026 with item#4 and python!"
        assert count_valid_words(sample) == 6
        assert count_valid_words("123 456 item#4 @user") == 0
        assert count_valid_words("   ") == 0
        assert count_valid_words("AI is awesome") == 3
        print("[PASS] Bài 8: count_valid_words")
    except Exception as e:
        print("[FAIL] Bài 8: count_valid_words ->", e)

    print("\n>>> HOÀN TẤT KIỂM THỬ NGÀY 3 <<<")
