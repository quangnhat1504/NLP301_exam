# NLP301c PE — Cheat Sheet Phòng Thi (100% Python Standard Library)

> **Quy định FPTU Đà Nẵng:** Chỉ dùng thư viện chuẩn (`re`, `string`, `math`, `collections`, `itertools`). **CẤM `nltk`, `spacy`, `numpy`, `pandas`, `scikit-learn` trong `Q1.py..Q4.py`!**

---

## 1. Bảng Ánh Xạ Nhanh: Đọc Đề Thấy Gì $\rightarrow$ Dùng Gì (Stdlib)

| Từ khóa trong đề | Pattern / Cấu trúc chuẩn (0 pip packages) |
| :--- | :--- |
| Trim spaces, single space, sentence case | `re.sub(r"\s+", " ", text).strip().capitalize()` |
| Remove digits / numbers | `re.sub(r"\s+", " ", re.sub(r"\d+", "", text)).strip()` |
| Remove consecutive duplicate **chars** (case-sensitive) | Stack list: `if not res or ch != res[-1]: res.append(ch)` |
| Remove consecutive duplicate **words** (ignore case, keep first) | `if not res or w.lower() != res[-1].lower(): res.append(w)` |
| Word frequency dict sorted A-Z | `dict(sorted(Counter(re.findall(r"\b[a-z0-9]+\b", text.lower())).items()))` |
| Term frequency (`count/total`, 2 decimals, A-Z) | `[f"{w}: {c[w]/total:.2f}" for w in sorted(c)]` |
| Jaccard similarity (2 decimals) | `round(len(s1 & s2) / len(s1 | s2), 2)` (nếu union rỗng $\rightarrow$ `0.0`) |
| Unique bigrams count | `words = text.lower().split(); len(set(zip(words, words[1:])))` |
| Word length counts (sorted length asc) | `dict(sorted(Counter(len(w) for w in re.findall(r"\b\w+\b", text)).items()))` |
| Keep order + remove duplicates | `list(dict.fromkeys(items))` |
| Match whole word dynamically (`query`) | `re.compile(rf"\b{re.escape(query)}\b", re.IGNORECASE)` |
| Split sentences keeping `. ! ?` | `[s.strip() for s in re.findall(r"[^.!?]+[.!?]?", p) if s.strip()]` |
| Sort case-insensitive A-Z | `sorted(items, key=str.lower)` |
| Valid IPv4 (4 ints `0..255`, no `-5`, no `a`) | `p.isascii() and p.isdigit() and 0 <= int(p) <= 255` (đủ 4 phần) |
| Isogram (no repeated letters) | `letters = [c.lower() for c in s if c.isalpha()]; len(letters) == len(set(letters))` |
| 2D array of sets `word_vowels[l][v]` | `[[set() for _ in range(max_v + 1)] for _ in range(max_l + 1)]` *(Cấm `*`!)* |

---

## 2. Thay Thế Các Bài Kiểu NLTK / spaCy Bằng 100% Pure Python Stdlib

Vì đề thi cấm dùng `nltk` và `spacy` trong `Q1.py..Q4.py`, dùng các mẫu tương đương bằng `re` & `collections`:

```python
import re
from collections import Counter

# 1. Tách dấu câu thành token riêng (thay cho NLTK WordPunctTokenizer)
# "can't." -> ['can', "'", 't', '.']
tokens = re.findall(r"\w+|[^\w\s]+", text)

# 2. Đếm tần suất & sắp xếp giảm dần (thay cho NLTK FreqDist)
# Lấy các từ dài < 4 ký tự giảm dần theo tần suất
words = re.findall(r"\b\w+\b", text)
short_words = [w for w in words if len(w) < 4]
top_words = [w for w, _ in Counter(short_words).most_common()]

# 3. Trích xuất đại từ nhân xưng (thay cho spaCy PRON/PRP — mẫu PDF Q4)
# Lấy He, She, I, you, it, we, they, me, him, us, them (loại his, my, your...)
pronouns = re.findall(r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b", text, flags=re.IGNORECASE)

# 4. Lọc Stopwords tiếng Anh phổ biến (thay cho nltk.corpus.stopwords)
COMMON_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "he", "in", "is", "it", "its", "of", "on", "that", "the",
    "to", "was", "were", "will", "with",
}
```

---

## 3. Regex 4 Trục Cốt Lõi

| Ký hiệu | Ý nghĩa | Ghi nhớ nhanh |
| :--- | :--- | :--- |
| `\b` | Word boundary | Khớp trọn từ `\bpython\b`, tránh dính chuỗi con |
| `\d` / `\D` | Chữ số / Không phải số | `\d{2}` đúng 2 chữ số; `\d+` nhiều chữ số |
| `\w` / `\s` | `[A-Za-z0-9_]` / khoảng trắng | `re.sub(r"\s+", " ", text).strip()` |
| `(...)` vs `(?:...)` | Capture vs Non-capture | `re.findall` chỉ trả phần trong `(...)`! Dùng `(?:...)` khi gom nhóm lặp hoặc OR |
| `^` và `$` | Đầu chuỗi & Cuối chuỗi | Kiểm tra toàn bộ chuỗi khớp mẫu |

### Các Regex hay ra trong PE + Câu mẫu PDF:
- **Email:** `r"[\w.-]+@[\w.-]+\.[a-zA-Z]+"`
- **`@username` (bỏ `@`, giữ thứ tự):** `list(dict.fromkeys(re.findall(r"@([A-Za-z0-9]+)", text)))`
- **`$tag` chỉ chữ cái:** `r"\$[A-Za-z]+\b"`
- **Job Title (Title Case $\ge 2$ từ):** `r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b"`
- **Chuỗi chứa ít nhất 3 chữ số (PDF Q1.1):** `r"^(?:.*\d){3,}"` *(hoặc `sum(c.isdigit() for c in s) >= 3`)*
- **Bắt đầu 1 chữ thường, kết thúc bằng 2 chữ số hoặc 3 nguyên âm (PDF Q1.2):**  
  `r"^[a-z].*(?:\d{2}|[aeiouAEIOU]{3})$"`

---

## 4. Bẫy Kinh Điển Cần Tránh Trong Phòng Thi

1. **Dấu câu dính vào từ:** đối chiếu kỹ Output mẫu của đề (nếu đề mẫu ra `'n,'` từ `'nam,'` như câu PDF Q3 thì dùng `.split()`; nếu đề nói *"ignore punctuation"* thì dùng `re.findall(r"\b\w+\b", text)`).
2. **Đặt tên folder/file:** **KHÔNG** thêm tên/MSSV trừ khi đề thi viết rõ bắt buộc thêm.
3. **Thư viện:** Chỉ dùng Python Standard Library trong `Q1.py..Q4.py`!
4. **Mảng 2 chiều:** `[[set() for _ in range(cols)] for _ in range(rows)]` (không dùng `*`).
5. **`.split()` vs `.split(" ")`:** Luôn dùng `.split()` (không đối số) để tránh sinh chuỗi rỗng `""`.
