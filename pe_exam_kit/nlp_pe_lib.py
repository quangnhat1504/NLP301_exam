"""
NLP301c PE - Pure Python Stdlib Helper & Snippet Library
=======================================================
Muc dich:
  1. Dong goi tap trung toan bo ham chuan da kiem chung cho NLP301c PE
     su dung 100% Python Standard Library (0 third-party imports).
  2. Tuong thich hoan toan voi quy dinh Phong Khao Thi FPTU Da Nang:
     KHONG import nltk, spacy, numpy, pandas, scikit-learn.

LUU Y QUAN TRONG KHI NOP BAI:
  - File nop bai (Q1.py, Q2.py, Q3.py, Q4.py) trong thu muc nop bai
    PHAI TU CHUA CODE DOC LAP (copy ham can thiet vao thang Q*.py),
    KHONG `import nlp_pe_lib` vi server cham bai khong co file nay!
"""

from __future__ import annotations

import re
import string
from collections import Counter
from typing import Iterable, List


COMMON_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "he", "in", "is", "it", "its", "of", "on", "that", "the",
    "to", "was", "were", "will", "with",
}

PERSONAL_PRONOUN_PATTERN = re.compile(
    r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b",
    flags=re.IGNORECASE,
)


# ==============================================================================
# 1. LAM SACH & CHUAN HOA VAN BAN
# ==============================================================================


def normalize_sentence_case(text: str) -> str:
    """Xoa khoang trang thua hai dau/giua cac tu va chuyen ve Sentence case."""
    if not text:
        return ""
    cleaned = re.sub(r"\s+", " ", text).strip()
    return cleaned.capitalize()


def remove_digits(text: str) -> str:
    """Xoa toan bo chu so va chuan hoa khoang trang."""
    if not text:
        return ""
    no_digits = re.sub(r"\d+", "", text)
    return re.sub(r"\s+", " ", no_digits).strip()


def remove_consecutive_chars(text: str) -> str:
    """Xoa ky tu lap lien tiep (case-sensitive)."""
    res: List[str] = []
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    return "".join(res)


def remove_consecutive_words(text: str) -> str:
    """Xoa tu lap lien tiep (case-insensitive), giu chu hoa/thuong cua tu dau."""
    res: List[str] = []
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    return " ".join(res)


def clean_word_list(sentence: str) -> List[str]:
    """Tach cau thanh danh sach tu va loai dau cau boc ngoai (.,!?"')."""
    if not sentence:
        return []
    punct = '.,!?"\''
    return [w.strip(punct) for w in sentence.strip().split() if w.strip(punct)]


def convert_file_to_lowercase(input_file: str, output_file: str) -> str:
    """Doc noi dung file, chuyen lowercase va ghi ra file moi (UTF-8)."""
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().lower()
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(content)
    return content


# ==============================================================================
# 2. THONG KE TAN SUAT, N-GRAM & DO TUONG DONG
# ==============================================================================


def tokenize_clean(text: str) -> List[str]:
    """Tach tu alphanumeric chu thuong, bo dau cau."""
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


def word_frequency(text: str) -> dict[str, int]:
    """Dem tan suat tu, tra ve dict sap xep A-Z."""
    counts = Counter(tokenize_clean(text))
    return dict(sorted(counts.items()))


def term_frequency(text: str) -> List[str]:
    """Tinh TF = count / total, sap xep A-Z, lam tron 2 chu so dang 'word: 0.xx'."""
    words = tokenize_clean(text)
    total = len(words)
    if total == 0:
        return []
    counts = Counter(words)
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]


def jaccard_similarity(s1: str, s2: str) -> float:
    """Do tuong dong Jaccard giua 2 cau, lam tron 2 chu so thap phan."""
    set1, set2 = set(tokenize_clean(s1)), set(tokenize_clean(s2))
    union = set1 | set2
    return round(len(set1 & set2) / len(union), 2) if union else 0.0


def count_unique_bigrams(text: str) -> int:
    """Dem so luong bigram khong trung lap (chu thuong, tach theo split)."""
    words = text.lower().split()
    return len(set(zip(words, words[1:])))


def word_length_counts(text: str) -> dict[int, int]:
    """Dem so tu ung voi tung do dai, sap xep do dai tang dan."""
    words = re.findall(r"\b\w+\b", text)
    counts = Counter(len(w) for w in words)
    return dict(sorted(counts.items()))


def words_at_least_k_times(words: List[str], k: int = 3) -> List[str]:
    """Tim cac tu xuat hien it nhat k lan (giu thu tu xuat hien dau tien)."""
    counts = Counter(words)
    seen = set()
    res = []
    for w in words:
        if counts[w] >= k and w not in seen:
            seen.add(w)
            res.append(w)
    return res


def word_percentage(word: str, text: str) -> float:
    """Tinh phan tram xuat hien cua word trong text (lam tron 2 chu so)."""
    words = re.findall(r"\b\w+\b", text.lower())
    if not words:
        return 0.0
    return round(words.count(word.lower()) / len(words) * 100, 2)


def sort_by_frequency(words: List[str]) -> List[str]:
    """Sap xep cac tu khong trung theo tan suat tang dan (tie -> A-Z)."""
    counts = Counter(words)
    return [w for w, _ in sorted(counts.items(), key=lambda item: (item[1], item[0]))]


# ==============================================================================
# 3. TRICH XUAT PATTERN VOI REGEX
# ==============================================================================


def extract_emails(text: str) -> List[str]:
    """Trich xuat tat ca dia chi email hop le trong text."""
    return re.findall(r"[\w.-]+@[\w.-]+\.[a-zA-Z]+", text)


def extract_usernames(text: str) -> List[str]:
    """Trich xuat @username (bo @, khong trung, giu thu tu)."""
    matches = re.findall(r"@([A-Za-z0-9]+)", text)
    return list(dict.fromkeys(matches))


def extract_tags(text: str) -> List[str]:
    """Trich xuat $tag chi gom chu cai sau $."""
    return re.findall(r"\$[A-Za-z]+\b", text)


def extract_alnum_with_digit(text: str) -> List[str]:
    """Loc tu chi gom chu + so (isalnum) va co it nhat 1 chu so."""
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]


def extract_job_titles(text: str) -> List[str]:
    """Trich xuat chuc danh Title Case tu 2 tu tro len."""
    return re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)


def extract_titlecase_words(text: str) -> List[str]:
    """Trich xuat tu Title Case (chu dau hoa, con lai thuong; loai viet hoa toan bo nhu AI)."""
    res: List[str] = []
    for raw in text.split():
        w = raw.strip(string.punctuation)
        if w and w.isalpha() and w != w.lower() and w[1:] == w[1:].lower():
            res.append(w)
    return res


def has_at_least_three_digits(text: str) -> bool:
    """Kiem tra chuoi co chua it nhat 3 chu so (o bat ky vi tri nao)."""
    return bool(re.search(r"^(?:.*\d){3,}", text))


def starts_lower_ends_2digits_or_3vowels(text: str) -> bool:
    """Bat dau bang 1 chu thuong, ket thuc bang 2 chu so hoac 3 nguyen am."""
    return bool(re.search(r"^[a-z].*(?:\d{2}|[aeiouAEIOU]{3})$", text))


# ==============================================================================
# 4. LOC TU, KHU TRUNG & XU LY CAU
# ==============================================================================


def unique_preserve_order(items: list) -> list:
    """Khu trung lap ma van giu nguyen thu tu xuat hien."""
    return list(dict.fromkeys(items))


def extract_keywords(sentence: str, stopwords_list: Iterable[str]) -> List[str]:
    """Chuyen lowercase, bo dau [.,!?], loc bo stopwords."""
    stop_set = {s.lower() for s in stopwords_list}
    cleaned = re.sub(r"[.,!?]", "", sentence.lower())
    return [w for w in cleaned.split() if w not in stop_set]


def search_sentences(paragraph: str, query: str) -> List[str]:
    """Tach cau giu dau .!? va loc cau chua query tron ven (\\bquery\\b)."""
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    pattern = re.compile(rf"\b{re.escape(query)}\b", re.IGNORECASE)
    return [s for s in sentences if pattern.search(s)]


def match_prefix(words: List[str], prefix: str) -> List[str]:
    """Loc tu bat dau bang prefix (case-insensitive), khu trung, sort A-Z."""
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    return sorted(matched, key=str.lower)


def first_last_chars(text: str | Iterable[str], min_len: int = 3) -> List[str]:
    """Ghep ky tu dau + cuoi cua moi tu (tach theo split) co do dai >= min_len."""
    words = text.split() if isinstance(text, str) else list(text)
    return [w[0] + w[-1] for w in words if len(w) >= min_len]


def first2_last2_chars(text: str) -> List[str]:
    """Ghep 2 ky tu dau + 2 ky tu cuoi cua moi tu co do dai >= 4."""
    words = re.findall(r"\b\w+\b", text)
    return [w[:2] + w[-2:] for w in words if len(w) >= 4]


def double_vowels_with_l(text: str) -> str:
    """Nhan doi nguyen am va chen 'l' o giua (vd: a -> ala)."""
    return re.sub(r"([aeiouAEIOU])", lambda m: m.group(1) + "l" + m.group(1), text)


def shorten_text(text: str, n: int) -> str:
    """Rut gon van ban bang cach bo n tu xuat hien nhieu nhat."""
    words = re.findall(r"\b\w+\b", text)
    counts = Counter(w.lower() for w in words)
    banned = {w for w, _ in counts.most_common(n)}
    return " ".join(w for w in words if w.lower() not in banned)


def longest_word_per_sentence(text: str) -> List[str]:
    """Tim tu dai nhat trong moi cau (tie -> giu tu dau tien)."""
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    result: List[str] = []
    for s in sentences:
        words = re.findall(r"\b[A-Za-z0-9]+\b", s)
        if words:
            result.append(max(words, key=len))
    return result


# ==============================================================================
# 5. KIEM TRA LOGIC (TRUE / FALSE) & CAU TRUC DU LIEU
# ==============================================================================


def is_spam(tweet: str) -> bool:
    """True neu co it nhat 1 tu xuat hien > 3 lan."""
    words = re.findall(r"\b\w+\b", tweet.lower())
    return any(c > 3 for c in Counter(words).values())


def is_same_word_usage(s1: str, s2: str) -> bool:
    """True neu 2 cau co cung phan bo tan suat tu."""
    w1 = re.findall(r"\b\w+\b", s1.lower())
    w2 = re.findall(r"\b\w+\b", s2.lower())
    return Counter(w1) == Counter(w2)


def has_repeated_question(text: str) -> bool:
    """True neu co cau hoi ket thuc bang '?' bi lap lai (ignore case)."""
    questions = [
        re.sub(r"\s+", " ", q.strip().lower())
        for q in re.findall(r"[^.?!]+\?", text)
    ]
    return len(questions) != len(set(questions))


def is_isogram(sentence: str) -> bool:
    """True neu khong co chu cai nao bi lap lai (bo qua ky tu khong phai chu)."""
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    return len(letters) == len(set(letters))


def is_valid_ipv4(text: str) -> bool:
    """True neu text la dia chi IPv4 hop le (4 phan nguyen 0..255)."""
    parts = text.strip().split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not (p.isascii() and p.isdigit()):
            return False
        if not (0 <= int(p) <= 255):
            return False
    return True


def build_word_vowels(words: List[str]) -> List[List[set[str]]]:
    """Tao mang 2 chieu word_vowels[l][v] (do dai l, so nguyen am v)."""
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
    grid: List[List[set[str]]] = [
        [set() for _ in range(max_v + 1)] for _ in range(max_l + 1)
    ]
    for l, v, w in items:
        grid[l][v].add(w)
    return grid


# ==============================================================================
# 6. THAY THE TAC VU NLP BANG 100% PYTHON STDLIB
# ==============================================================================


def split_punctuation(text: str) -> List[str]:
    """Tach tu va dau cau thanh token rieng bang `re` (thay WordPunctTokenizer)."""
    return re.findall(r"\w+|[^\w\s]+", text)


def short_words_by_freq(text: str, max_len: int = 4) -> List[str]:
    """Loc tu co do dai < max_len va sap xep giam dan tan suat bang Counter."""
    words = re.findall(r"\b\w+\b", text)
    short = [w for w in words if len(w) < max_len]
    return [w for w, _ in Counter(short).most_common()]


def extract_personal_pronouns(text: str) -> List[str]:
    """Trich xuat dai tu nhan xung bang `re` (loai tu so huu his, my, your...)."""
    return PERSONAL_PRONOUN_PATTERN.findall(text)


def remove_common_stopwords(
    text: str,
    stopwords_set: Iterable[str] | None = None,
) -> List[str]:
    """Loc bo stopwords tieng Anh bang `re` + `set` (khong can NLTK)."""
    stop = {s.lower() for s in (stopwords_set or COMMON_STOPWORDS)}
    words = re.findall(r"\b[a-z]+\b", text.lower())
    return [w for w in words if w not in stop]
