"""
CHẶNG 1: BỘ KHUNG CODE CHUẨN (CORE TEMPLATES) - NLP301
Tổng hợp các hàm cốt lõi phục vụ ôn tập và thi Practical Exam môn NLP301.
Tất cả hàm đều được viết chuẩn dạng def, có type annotations và docstrings.
"""

import re
import string
from collections import Counter
from typing import Any, Dict, List, Optional, Set, Tuple


# ==============================================================================
# NHÓM 1: LÀM SẠCH & CHUẨN HÓA VĂN BẢN
# ==============================================================================

# 1A. Chuẩn hóa khoảng trắng + Sentence case (SU26)
def normalize_sentence_case(text: str) -> str:
    """Gộp nhiều khoảng trắng thành 1 dấu cách, strip hai đầu, viết hoa chữ cái đầu tiên."""
    cleaned = re.sub(r'\s+', ' ', text).strip()
    return cleaned.capitalize()  # Chữ đầu viết hoa, còn lại viết thường


# 1B. Xóa toàn bộ chữ số & chuẩn hóa khoảng trắng (SP26)
def remove_digits(text: str) -> str:
    r"""Xóa tất cả chữ số (\d+) và chuẩn hóa khoảng trắng dư thừa."""
    no_digits = re.sub(r'\d+', '', text)
    return re.sub(r'\s+', ' ', no_digits).strip()


# 1C. Xóa ký tự lặp liên tiếp (case-sensitive) (SP26)
def remove_consecutive_chars(text: str) -> str:
    """Xóa các ký tự trùng lặp đứng liền kề nhau, có phân biệt hoa/thường."""
    res = []
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    return ''.join(res)


# 1D. Xóa từ lặp liên tiếp (case-insensitive, giữ nguyên chữ hoa/thường của từ đầu) (SU26)
def remove_consecutive_words(text: str) -> str:
    """Xóa các từ lặp đứng liền kề (không phân biệt hoa/thường), giữ nguyên chữ hoa/thường từ đầu tiên."""
    res = []
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    return ' '.join(res)


# ==============================================================================
# NHÓM 2: THỐNG KÊ TẦN SUẤT, N-GRAM & ĐỘ TƯƠNG ĐỒNG
# ==============================================================================

def tokenize_clean(text: str) -> List[str]:
    """Hàm tách từ chuẩn: chuyển chữ thường, trích xuất từ chỉ gồm chữ cái và số, bỏ dấu câu.
    Lưu ý: Nếu đề thi yêu cầu chỉ bỏ dấu câu cụ thể như . , ! ?
    thì dùng: re.sub(r'[.,!?]', '', text.lower()).split()
    """
    return re.findall(r'\b[a-z0-9]+\b', text.lower())


# 2A. Đếm tần suất từ, trả về dict sắp xếp A-Z (FA25, SP26)
def word_frequency(text: str) -> Dict[str, int]:
    """Đếm tần suất xuất hiện của từng từ, trả về dict sắp xếp theo alphabet key tăng dần."""
    counts = Counter(tokenize_clean(text))
    return dict(sorted(counts.items()))


# 2B. Term Frequency (count / total), sắp xếp A-Z, làm tròn 2 chữ số (SU26)
def term_frequency(text: str) -> List[str]:
    """Tính Term Frequency = count / total_words, sắp xếp A-Z, định dạng dạng chuỗi 'word: 0.xx'."""
    words = tokenize_clean(text)
    total = len(words)
    if total == 0:
        return []
    counts = Counter(words)
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]


# 2C. Jaccard Similarity giữa 2 câu (SU26)
def jaccard_similarity(s1: str, s2: str) -> float:
    """Tính độ tương đồng Jaccard giữa 2 câu: |A ∩ B| / |A ∪ B|, làm tròn 2 chữ số thập phân."""
    set1, set2 = set(tokenize_clean(s1)), set(tokenize_clean(s2))
    union = set1 | set2
    return round(len(set1 & set2) / len(union), 2) if union else 0.0


# 2D. Đếm số lượng Unique Bigrams (SP26)
def count_unique_bigrams(text: str) -> int:
    """Tách theo split() chữ thường, tạo các cặp bigram liền kề và đếm số bigram không trùng lặp."""
    words = text.lower().split()
    bigrams = set(zip(words, words[1:]))
    return len(bigrams)


# 2E. Đếm số từ theo từng độ dài, sắp xếp độ dài tăng dần (SU26)
def word_length_counts(text: str) -> Dict[int, int]:
    """Đếm số lượng từ ứng với mỗi độ dài (length), trả về dict sắp xếp theo length tăng dần."""
    words = re.findall(r'\b\w+\b', text)
    counts = Counter(len(w) for w in words)
    return dict(sorted(counts.items()))


# ==============================================================================
# NHÓM 3: TRÍCH XUẤT PATTERN VỚI REGEX (re)
# ==============================================================================

# 3A. Trích xuất email (chứa @ và ít nhất 1 dấu . sau @) (SP26)
def extract_emails(text: str) -> List[str]:
    """Tìm tất cả địa chỉ email hợp lệ trong văn bản."""
    return re.findall(r'[\w.-]+@[\w.-]+\.[a-zA-Z]+', text)


# 3B. Trích xuất @username (bỏ @, không trùng, GIỮ THỨ TỰ) (SP26)
def extract_usernames(text: str) -> List[str]:
    """Trích xuất username bắt đầu bằng @ (bỏ ký tự @), loại bỏ trùng lặp và giữ nguyên thứ tự."""
    matches = re.findall(r'@([A-Za-z0-9]+)', text)
    return list(dict.fromkeys(matches))


# 3C. Trích xuất $tag chỉ gồm chữ cái sau $ (SP26)
def extract_tags(text: str) -> List[str]:
    """Trích xuất chuỗi tag bắt đầu bằng ký tự $ và theo sau là các chữ cái."""
    return re.findall(r'\$[A-Za-z]+\b', text)


# 3D. Từ chỉ gồm chữ + số (alphanumeric) và có ít nhất 1 chữ số (FA25)
def extract_alnum_with_digit(text: str) -> List[str]:
    """Tách theo khoảng trắng, lọc từ isalnum() và chứa ít nhất một chữ số."""
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]


# 3E. Trích xuất Job Title viết hoa đầu mỗi từ, >= 2 từ (SP26)
def extract_job_titles(text: str) -> List[str]:
    """Trích xuất chức danh gồm ít nhất 2 từ viết hoa chữ cái đầu (Title Case).
    Lưu ý: Nếu đầu câu có 2 từ viết hoa liền nhau (vd: 'The Manager'), regex thuần sẽ bắt luôn
    trừ khi có ngữ cảnh POS/NER.
    """
    return re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b', text)


# ==============================================================================
# NHÓM 4: LỌC TỪ, KHỬ TRÙNG GIỮ THỨ TỰ & TÁCH CÂU TRUY VẤN
# ==============================================================================

# 4A. Khử trùng lặp GIỮ THỨ TỰ (dùng chung cho mọi bài)
def unique_preserve_order(items: list) -> list:
    """Khử các phần tử trùng lặp trong list mà vẫn bảo toàn thứ tự xuất hiện ban đầu."""
    return list(dict.fromkeys(items))


# 4B. Loại bỏ Stopwords cố định (SP26)
def extract_keywords(sentence: str, stopwords: List[str]) -> List[str]:
    """Loại bỏ dấu câu [.,!?], chuyển về chữ thường và lọc bỏ các từ thuộc stopwords."""
    stop_set = set(stopwords)  # Chuyển sang set để tra cứu O(1)
    cleaned = re.sub(r'[.,!?]', '', sentence.lower())
    return [w for w in cleaned.split() if w not in stop_set]


# 4C. Tách đoạn thành câu (giữ dấu . ? !) & lọc câu chứa từ khóa trọn vẹn (SU26)
def search_sentences(paragraph: str, query: str) -> List[str]:
    r"""Tách đoạn văn thành từng câu và lọc các câu chứa query dạng từ trọn vẹn (\bquery\b)."""
    sentences = [s.strip() for s in re.findall(r'[^.!?]+[.!?]?', paragraph) if s.strip()]
    pattern = re.compile(rf'\b{re.escape(query)}\b', re.IGNORECASE)
    return [s for s in sentences if pattern.search(s)]


# 4D. Lọc từ theo Prefix (không phân biệt hoa thường, khử trùng, sort A-Z theo lower) (SU26)
def match_prefix(words: List[str], prefix: str) -> List[str]:
    """Lọc danh sách từ bắt đầu bằng prefix (case-insensitive), khử trùng lặp và sắp xếp A-Z."""
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    return sorted(matched, key=str.lower)


# ==============================================================================
# NHÓM 5: KIỂM TRA LOGIC (TRUE / FALSE)
# ==============================================================================

# 5A. Phát hiện Spam (có từ xuất hiện > 3 lần) (SP26)
def is_spam(tweet: str) -> bool:
    """Kiểm tra tweet có từ nào xuất hiện lớn hơn 3 lần hay không."""
    words = re.findall(r'\b\w+\b', tweet.lower())
    return any(c > 3 for c in Counter(words).values())


# 5B. Kiểm tra 2 câu giống nhau về tần suất từ (SP26)
def is_same_word_usage(s1: str, s2: str) -> bool:
    """Kiểm tra 2 câu có phân bố tần suất từ giống hệt nhau không."""
    w1 = re.findall(r'\b\w+\b', s1.lower())
    w2 = re.findall(r'\b\w+\b', s2.lower())
    return Counter(w1) == Counter(w2)


# 5C. Phát hiện câu hỏi lặp lại kết thúc bằng '?' (SP26)
def has_repeated_question(text: str) -> bool:
    """Kiểm tra xem trong đoạn có câu hỏi kết thúc bằng '?' bị lặp lại không."""
    questions = [q.strip().lower() for q in re.findall(r'[^.!?]+\?', text)]
    return len(questions) != len(set(questions))


# 5D. Kiểm tra Isogram (không lặp chữ cái, bỏ qua hoa thường & ký tự không phải chữ) (FA25)
def is_isogram(sentence: str) -> bool:
    """Kiểm tra xem chuỗi có phải là isogram (mỗi chữ cái xuất hiện đúng 1 lần)."""
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    return len(letters) == len(set(letters))


# 5E. Kiểm tra địa chỉ IPv4 hợp lệ (SU26)
def is_valid_ipv4(text: str) -> bool:
    """Kiểm tra định dạng địa chỉ IPv4 hợp lệ (4 octet, mỗi octet từ 0-255)."""
    parts = text.strip().split('.')
    if len(parts) != 4:
        return False
    for p in parts:
        if not (p.isascii() and p.isdigit()):
            return False
        val = int(p)
        if not (0 <= val <= 255):
            return False
        # Nếu đề cấm số 0 đứng đầu (vd '01'):
        # if len(p) > 1 and p[0] == '0': return False
    return True


# ==============================================================================
# NHÓM 6: THAY THẾ TÁC VỤ NLP BẰNG 100% PYTHON STDLIB (KHÔNG NLTK / SPACY)
# ==============================================================================

COMMON_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "he", "in", "is", "it", "its", "of", "on", "that", "the",
    "to", "was", "were", "will", "with",
}


# 6A. Tách toàn bộ dấu câu thành token riêng bằng `re` (thay WordPunctTokenizer)
def tokenize_wordpunct(text: str) -> List[str]:
    """Tách từ và dấu câu thành các token độc lập bằng pure Python regex."""
    return re.findall(r"\w+|[^\w\s]+", text)


# 6B. Đếm tần suất & sắp xếp giảm dần bằng Counter (thay NLTK FreqDist)
def get_top_words_freqdist(words: List[str], k: Optional[int] = None) -> List[str]:
    """Tính phân phối tần suất và trả về danh sách từ theo thứ tự giảm dần."""
    counts = Counter(words)
    return [w for w, _ in counts.most_common(k)]


# 6C. Trích xuất đại từ nhân xưng bằng `re` (thay spaCy PRON/PRP — bỏ his, my, your...)
def extract_personal_pronouns(text: str) -> List[str]:
    """Trích xuất đại từ nhân xưng (I, you, he, she, it, we, they, me, him, us, them)."""
    return re.findall(
        r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b",
        text,
        flags=re.IGNORECASE,
    )


# 6D. Lọc bỏ stopwords tiếng Anh phổ biến bằng `re` + `set` (thay NLTK stopwords)
def remove_common_stopwords(text: str, stopwords: Optional[Set[str]] = None) -> List[str]:
    """Tách từ chữ thường và loại bỏ stopwords bằng tập từ chuẩn."""
    stop_set = {s.lower() for s in (stopwords or COMMON_STOPWORDS)}
    return [w for w in re.findall(r"\b[a-z]+\b", text.lower()) if w not in stop_set]
