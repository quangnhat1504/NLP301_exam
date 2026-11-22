import re
from collections import Counter

# 5A. Phát hiện Spam (có từ xuất hiện > 3 lần) (SP26)
def is_spam(tweet: str) -> bool:
    words = re.findall(r'\b\w+\b', tweet.lower())
    return any(c > 3 for c in Counter(words).values())

# 5B. Kiểm tra 2 câu giống nhau về tần suất từ (SP26)
def is_same_word_usage(s1: str, s2: str) -> bool:
    w1 = re.findall(r'\b\w+\b', s1.lower())
    w2 = re.findall(r'\b\w+\b', s2.lower())
    return Counter(w1) == Counter(w2)

# 5C. Phát hiện câu hỏi lặp lại kết thúc bằng '?' (SP26)
def has_repeated_question(text: str) -> bool:
    questions = [q.strip().lower() for q in re.findall(r'[^.!?]+\?', text)]
    return len(questions) != len(set(questions))

# 5D. Kiểm tra Isogram (không lặp chữ cái, bỏ qua hoa thường & ký tự không phải chữ) (FA25)
def is_isogram(sentence: str) -> bool:
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    return len(letters) == len(set(letters))

# 5E. Kiểm tra địa chỉ IPv4 hợp lệ (SU26)
def is_valid_ipv4(text: str) -> bool:
    parts = text.strip().split('.')
    if len(parts) != 4:
        return False
    for p in parts:
        if not (p.isascii() and p.isdigit()):
            return False
        val = int(p)
        if not (0 <= val <= 255):
            return False
        # Nếu đề cấm số 0 đứng đầu (vd "01"): if len(p) > 1 and p[0] == '0': return False
    return True


if __name__ == "__main__":
    print("--- Demo Nhóm 5 ---")
    print("is_spam ('buy buy buy buy now'):", is_spam("buy buy buy buy now"))
    print("is_same_word_usage ('NLP is fun', 'fun is NLP'):", is_same_word_usage("NLP is fun", "fun is NLP"))
    print("has_repeated_question ('Who are you? Where are you? Who are you?'):", has_repeated_question("Who are you? Where are you? Who are you?"))
    print("is_isogram ('Machine'):", is_isogram("Machine"))
    print("is_isogram ('Language'):", is_isogram("Language"))
    print("is_valid_ipv4 ('192.168.1.1'):", is_valid_ipv4("192.168.1.1"))
    print("is_valid_ipv4 ('256.0.0.1'):", is_valid_ipv4("256.0.0.1"))
