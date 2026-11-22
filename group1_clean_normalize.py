import re
import string

# 1A. Chuẩn hóa khoảng trắng + Sentence case (SU26)
def normalize_sentence_case(text: str) -> str:
    cleaned = re.sub(r'\s+', ' ', text).strip()
    return cleaned.capitalize()  # Chữ đầu viết hoa, còn lại viết thường

# 1B. Xóa toàn bộ chữ số & chuẩn hóa khoảng trắng (SP26)
def remove_digits(text: str) -> str:
    no_digits = re.sub(r'\d+', '', text)
    return re.sub(r'\s+', ' ', no_digits).strip()

# 1C. Xóa ký tự lặp liên tiếp (case-sensitive) (SP26)
def remove_consecutive_chars(text: str) -> str:
    res = []
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    return ''.join(res)

# 1D. Xóa từ lặp liên tiếp (case-insensitive, giữ nguyên chữ hoa/thường của từ đầu) (SU26)
def remove_consecutive_words(text: str) -> str:
    res = []
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    return ' '.join(res)


if __name__ == "__main__":
    print("--- Demo Nhóm 1 ---")
    s1 = "   hELLO    wORLD!  tHIS  is   NLP.  "
    print("normalize_sentence_case:", normalize_sentence_case(s1))

    s2 = "User 123 has 45 apples and 007 oranges."
    print("remove_digits:", remove_digits(s2))

    s3 = "bookkeeper"
    print("remove_consecutive_chars:", remove_consecutive_chars(s3))

    s4 = "This is is a a test Test string string"
    print("remove_consecutive_words:", remove_consecutive_words(s4))
