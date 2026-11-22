import re
from collections import Counter

# Hàm tách từ chuẩn (bỏ dấu câu, chuyển chữ thường)
def tokenize_clean(text: str) -> list[str]:
    return re.findall(r'\b[a-z0-9]+\b', text.lower())
    # Lưu ý: nếu đề chỉ yêu cầu bỏ dấu câu cụ thể như . , ! ?
    # thì dùng: re.sub(r'[.,!?]', '', text.lower()).split()

# 2A. Đếm tần suất từ, trả về dict sắp xếp A-Z (FA25, SP26)
def word_frequency(text: str) -> dict[str, int]:
    counts = Counter(tokenize_clean(text))
    return dict(sorted(counts.items()))

# 2B. Term Frequency (count / total), sắp xếp A-Z, làm tròn 2 chữ số (SU26)
def term_frequency(text: str) -> list[str]:
    words = tokenize_clean(text)
    total = len(words)
    if total == 0:
        return []
    counts = Counter(words)
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]

# 2C. Jaccard Similarity giữa 2 câu (SU26)
def jaccard_similarity(s1: str, s2: str) -> float:
    set1, set2 = set(tokenize_clean(s1)), set(tokenize_clean(s2))
    union = set1 | set2
    return round(len(set1 & set2) / len(union), 2) if union else 0.0

# 2D. Đếm số lượng Unique Bigrams (SP26)
def count_unique_bigrams(text: str) -> int:
    words = text.lower().split()
    bigrams = set(zip(words, words[1:]))
    return len(bigrams)

# 2E. Đếm số từ theo từng độ dài, sắp xếp độ dài tăng dần (SU26)
def word_length_counts(text: str) -> dict[int, int]:
    words = re.findall(r'\b\w+\b', text)
    counts = Counter(len(w) for w in words)
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    print("--- Demo Nhóm 2 ---")
    text = "Natural language processing is fun. Processing language is cool!"
    print("word_frequency:", word_frequency(text))
    print("term_frequency:", term_frequency(text))
    print("jaccard_similarity:", jaccard_similarity("I like NLP", "I like Deep Learning"))
    print("count_unique_bigrams:", count_unique_bigrams("AI is cool and AI is fun"))
    print("word_length_counts:", word_length_counts("Short and longer words"))
