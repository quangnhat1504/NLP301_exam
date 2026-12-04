"""
Nhóm 6: Thay thế các tác vụ NLP phổ biến bằng 100% Python Standard Library
(Không dùng nltk, spacy, numpy, pandas hay bất kỳ gói pip nào)
"""
import re
from collections import Counter
from typing import Optional

COMMON_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "he", "in", "is", "it", "its", "of", "on", "that", "the",
    "to", "was", "were", "will", "with",
}


# 6A. Tách toàn bộ dấu câu thành token riêng bằng `re` (thay WordPunctTokenizer)
def tokenize_wordpunct(text: str) -> list[str]:
    return re.findall(r"\w+|[^\w\s]+", text)


# 6B. Đếm tần suất & sắp xếp giảm dần bằng Counter (thay FreqDist)
def get_top_words_freqdist(words: list[str], k: Optional[int] = None) -> list[str]:
    return [w for w, _ in Counter(words).most_common(k)]


# 6C. Trích xuất đại từ nhân xưng bằng `re` (loại bỏ đại từ sở hữu his, my, your...)
def extract_personal_pronouns(text: str) -> list[str]:
    return re.findall(
        r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b",
        text,
        flags=re.IGNORECASE,
    )


# 6D. Lọc stopwords bằng `re` + `set`
def remove_common_stopwords(text: str, stopwords: Optional[set[str]] = None) -> list[str]:
    stop = {s.lower() for s in (stopwords or COMMON_STOPWORDS)}
    return [w for w in re.findall(r"\b[a-z]+\b", text.lower()) if w not in stop]


if __name__ == "__main__":
    print("--- Demo Nhóm 6 (100% Python Stdlib) ---")
    sample_text = "Hello, world! Welcome to NLP301 exam. He told his mom."
    tokens = tokenize_wordpunct(sample_text)
    print("6A tokenize_wordpunct:", tokens)
    print("6B get_top_words_freqdist:", get_top_words_freqdist(tokens, k=3))
    print("6C extract_personal_pronouns:", extract_personal_pronouns(sample_text))
    print("6D remove_common_stopwords:", remove_common_stopwords(sample_text))
