"""
NLP301c PE - Offline Helper & Snippet Library
============================================
Muc dich:
  1. Dong goi tap trung toan bo ham chuan da kiem chung cho NLP301c PE
     (Nhom 1 -> Nhom 6 + cac dang de SU23..SU26 + 4 cau mau trong PDF huong dan).
  2. Ho tro nap tai nguyen NLTK/spaCy offline an toan (tu dong tim local nltk_data).

LUU Y QUAN TRONG KHI NOP BAI:
  - File nop bai (Q1.py, Q2.py, Q3.py, Q4.py) trong thu muc NhatDQ_DE200497_NLP301c/
    PHAI TU CHUA CODE DOC LAP (copy ham can thiet vao thang Q*.py),
    KHONG `import nlp_pe_lib` vi server cham bai khong co file nay!
"""

from __future__ import annotations

import os
import re
from collections import Counter
from pathlib import Path
from typing import Iterable, List, Optional, Tuple


# ==============================================================================
# 0. OFFLINE RESOURCE LOADER (NLTK + spaCy)
# ==============================================================================

_SPACY_NLP = None


def configure_offline_nltk_data(extra_dirs: Optional[Iterable[str]] = None) -> List[str]:
    """Dang ky thu muc nltk_data cuc bo (neu co) de chay offline khong loi."""
    import nltk

    candidates: List[Path] = []
    kit_dir = Path(__file__).resolve().parent
    candidates.append(kit_dir / "nltk_data")
    candidates.append(kit_dir.parent / "nltk_data")
    if extra_dirs:
        candidates.extend(Path(p) for p in extra_dirs)

    appdata = os.environ.get("APPDATA")
    if appdata:
        candidates.append(Path(appdata) / "nltk_data")

    for p in candidates:
        p_str = str(p)
        if p.exists() and p_str not in nltk.data.path:
            nltk.data.path.insert(0, p_str)
    return list(nltk.data.path)


def get_spacy_model(model: str = "en_core_web_sm"):
    """Load spaCy model 1 lan (cache trong memory) de chay nhanh va on dinh."""
    global _SPACY_NLP
    if _SPACY_NLP is None:
        import spacy

        _SPACY_NLP = spacy.load(model)
    return _SPACY_NLP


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


def first_last_chars(text: str, min_len: int = 3) -> List[str]:
    """Ghep ky tu dau + cuoi cua moi tu (tach theo split) co do dai >= min_len."""
    words = text.split() if isinstance(text, str) else list(text)
    return [w[0] + w[-1] for w in words if len(w) >= min_len]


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
# 6. NLTK & SPACY (CHUAN PHONG THI OFFLINE)
# ==============================================================================


def split_punctuation_nltk(text: str) -> List[str]:
    """Tach tu va toan bo dau cau bang WordPunctTokenizer."""
    from nltk.tokenize import WordPunctTokenizer

    return WordPunctTokenizer().tokenize(text)


def short_words_freqdist(text: str, max_len: int = 4) -> List[str]:
    """Loc tu co do dai < max_len va sap xep giam dan tan suat bang NLTK FreqDist."""
    from nltk import FreqDist

    words = re.findall(r"\b\w+\b", text)
    short = [w for w in words if len(w) < max_len]
    return [w for w, _ in FreqDist(short).most_common()]


def extract_nouns_spacy(text: str, model: str = "en_core_web_sm") -> List[str]:
    """Trich xuat tat ca danh tu (NOUN, PROPN) bang spaCy."""
    nlp = get_spacy_model(model)
    doc = nlp(text)
    return [t.text for t in doc if t.pos_ in ("NOUN", "PROPN")]


def extract_entities_spacy(
    text: str, model: str = "en_core_web_sm"
) -> List[Tuple[str, str]]:
    """Trich xuat Named Entities (ent.text, ent.label_) bang spaCy."""
    nlp = get_spacy_model(model)
    doc = nlp(text)
    return [(ent.text, ent.label_) for ent in doc.ents]


def extract_personal_pronouns(text: str, model: str = "en_core_web_sm") -> List[str]:
    """Trich xuat dai tu nhan xung (PRP: He, She, I, they...; bo qua PRP$/his/my)."""
    nlp = get_spacy_model(model)
    doc = nlp(text)
    return [
        t.text
        for t in doc
        if t.pos_ == "PRON" and t.tag_ == "PRP" and t.morph.get("Poss") != ["Yes"]
    ]
