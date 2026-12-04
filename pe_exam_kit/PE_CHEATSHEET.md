# NLP301c PE — Cheat Sheet Phòng Thi (Tra Cứu 5 Giây)

> **Thí sinh:** Đặng Quang Nhật (`DE200497`) — Thư mục nộp: `NhatDQ_DE200497_NLP301c/` (`Q1.py`–`Q4.py`)

---

## 1. Bảng Ánh Xạ Nhanh: Đọc Đề Thấy Gì $\rightarrow$ Dùng Gì

| Từ khóa trong đề | Pattern / Cấu trúc chuẩn |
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

## 2. Regex 4 Trục Cốt Lõi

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

## 3. NLTK & spaCy (Offline-Safe)

```python
# 1. NLTK WordPunctTokenizer (SU23 Q2) -> tách dấu ' thành token riêng
from nltk.tokenize import WordPunctTokenizer
tokens = WordPunctTokenizer().tokenize(text)  # "can't." -> ['can', "'", 't', '.']

# 2. NLTK FreqDist (SU23 Q3) -> sắp xếp giảm dần theo tần suất
from nltk import FreqDist
fdist = FreqDist(words)
top_words = [w for w, _ in fdist.most_common()]

# 3. NLTK Stopwords / POS / WordNet
from nltk.corpus import stopwords, wordnet
stop_set = set(stopwords.words("english"))

# 4. spaCy POS / NER / Pronouns (SP24, SU24, PDF Q4)
import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp(text)
nouns = [t.text for t in doc if t.pos_ in ("NOUN", "PROPN")]
ents  = [(ent.text, ent.label_) for ent in doc.ents]
# Đại từ nhân xưng (He, She, they...) — loại bỏ từ sở hữu như "his", "my" (PRP$):
prons = [t.text for t in doc if t.pos_ == "PRON" and t.tag_ == "PRP" and t.morph.get("Poss") != ["Yes"]]
```

---

## 4. Bẫy Kinh Điển Cần Tránh Trong Phòng Thi

1. **Dấu câu dính vào từ:**
   - Nếu đề bảo *"ignore punctuation"*: dùng `re.findall(r"\b\w+\b", text)` hoặc `re.sub(r"[.,!?]", "", text)`.
   - Nếu đề lấy ví dụ như PDF Q3 (`'xin chao viet nam, chao cac ban'` $\rightarrow$ `['xn', 'co', 'vt', 'n,', 'co', 'cc', 'bn']`): đề tách bằng `.split()` trực tiếp nên `'nam,'` thành `'n,'`! Luôn **đối chiếu kỹ Output mẫu của đề** để chọn `.split()` hay regex!
2. **Đại từ sở hữu (`his`, `her`, `my`) vs Đại từ nhân xưng (`He`, `She`):**
   - Trong spaCy, cả `He` và `his` đều có `t.pos_ == "PRON"`, nhưng `his` có `t.tag_ == "PRP$"` / `Poss=["Yes"]`. Đề PDF Q4 chỉ lấy `He`, `He`, `She` $\rightarrow$ lọc `t.tag_ == "PRP"`.
3. **`.split()` vs `.split(" ")`:** Luôn dùng `.split()` (không đối số) để tự bỏ khoảng trắng thừa đầu/cuối và nhiều dấu cách liên tiếp.
4. **Mảng 2 chiều bằng `*`:** `[[set()] * cols] * rows` làm mọi ô trỏ cùng 1 `set`! Phải dùng list comprehension `[[set() for _ in range(cols)] for _ in range(rows)]`.
5. **Thư viện bên ngoài khi nộp:** File trong `NhatDQ_DE200497_NLP301c/` phải tự chứa 100%, không import `nlp_pe_lib` hay gọi `nltk.download()`.
