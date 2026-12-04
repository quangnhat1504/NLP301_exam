# NLP301c PE — Cheat Sheet Phòng Thi (100% Python Standard Library)

> **Quy định FPTU Đà Nẵng:** Chỉ dùng thư viện chuẩn (`re`, `string`, `math`, `collections`, `itertools`). **CẤM `nltk`, `spacy`, `numpy`, `pandas`, `scikit-learn` trong `Q1.py..Q4.py`!**  
> **Cách dùng file này:** Mỗi dạng câu hỏi gồm **Hàm chuẩn sát đề thi** + **Biến thể (Variants)** + **Công thức dự phòng (chọn lọc từ `super_cheat_sheet`)**, kèm `# Input` $\rightarrow$ `# Bước biến đổi` $\rightarrow$ `# Output` để tra cứu trong 5 giây.

---

## 1. Quy Luật Chung Của Các Đề Gần Đây (FA25 $\rightarrow$ SP26 $\rightarrow$ SU26)

| Câu | Điểm | Dạng bài thường gặp nhất | Tên hàm hay gặp trong đề |
| :---: | :---: | :--- | :--- |
| **Q1** | **2đ** | Làm sạch chuỗi cơ bản, đếm từ, xóa chữ số, Jaccard, trích Email | `normalize_sentence_case`, `clean_system_log`, `count_word_frequency`, `count_lowercase_words`, `jaccard_similarity`, `extract_emails` |
| **Q2** | **2đ** | Khử lặp liên tiếp, Term Frequency, Bigram, lọc từ tích cực / từ dài | `remove_consecutive_words`, `remove_consecutive_chars`, `term_frequency`, `count_unique_bigrams`, `extract_usernames`, `extract_positive_words`, `extract_long_words` |
| **Q3** | **3đ** | Regex có điều kiện chặt hoặc đếm nhóm/tách câu | `word_length_counts`, `search_sentences`, `is_spam`, `extract_forum_tags`, `extract_capitalized_words`, `extract_job_titles`, `extract_alnum_with_digit` |
| **Q4** | **3đ** | Logic nhiều edge-case, lọc từ khóa stopwords, mảng 2D, công thức NLP | `is_valid_ipv4`, `match_prefix`, `extract_keywords`, `are_identical_word_usage`, `has_repeated_questions`, `longest_word_per_sentence`, `is_isogram`, `build_word_vowels` |

---

## 2. Bộ Hàm Chuẩn & Biến Thể Theo Từng Nhóm Câu Hỏi

### Nhóm 1: Làm Sạch & Biến Đổi Chuỗi

#### 1.1 Chuẩn hóa khoảng trắng + Sentence case / Title case / Nhiều câu
```python
import re

# [GỐC - SU26] Chuẩn hóa khoảng trắng + Sentence case cả chuỗi
def normalize_sentence_case(text: str) -> str:
    # Input : "   nATURAL     LANGUAGE     PROCESSING is FUN."
    # Bước 1: Gộp khoảng trắng thành 1 dấu cách & strip 2 đầu -> "nATURAL LANGUAGE PROCESSING is FUN."
    cleaned = re.sub(r"\s+", " ", text).strip()
    # Bước 2: Viết hoa đúng chữ cái đầu tiên, còn lại chữ thường
    # Output: "Natural language processing is fun."
    return cleaned.capitalize()

# [VARIANT A] Đổi từng câu riêng biệt thành Sentence case (khi có nhiều câu . ! ?)
def normalize_multi_sentences(text: str) -> str:
    # Input : "  hello   WORLD.  how ARE you?  fine! "
    parts = [re.sub(r"\s+", " ", s).strip().capitalize() for s in re.findall(r"[^.!?]+[.!?]?", text) if s.strip()]
    # Output: "Hello world. How are you? Fine!"
    return " ".join(parts)

# [VARIANT B] Title Case từng từ (chữ đầu mỗi từ viết hoa)
def normalize_title_case(text: str) -> str:
    # Input : "   nATURAL   language   PROCESSING  "
    # Output: "Natural Language Processing"
    return " ".join(w.capitalize() for w in text.split())
```

#### 1.2 Xóa / Thay thế chữ số, HTML & ký tự đặc biệt
```python
import re

# [GỐC - SP26] Xóa toàn bộ chữ số (kể cả dính vào chữ như Error404)
def clean_system_log(text: str) -> str:
    # Input : "Error404 occurred at 10:45 on server123"
    no_digits = re.sub(r"\d+", "", text)
    # Output: "Error occurred at : on server"
    return re.sub(r"\s+", " ", no_digits).strip()

# [VARIANT A] Chỉ xóa số ĐỨNG RIÊNG LẺ (giữ nguyên 'Error404', 'server123')
def remove_standalone_numbers(text: str) -> str:
    # Input : "Error404 occurred at 10 and 45 on server123"
    # Output: "Error404 occurred at and on server123"
    return re.sub(r"\s+", " ", re.sub(r"\b\d+\b", "", text)).strip()

# [VARIANT B] Che (mask) chữ số bằng '*' hoặc '#'
def mask_digits(text: str, mask_char: str = "*") -> str:
    # Input : "Order 1234 paid at 09:30" -> "Order **** paid at **:**"
    return re.sub(r"\d", mask_char, text)

# [VARIANT C] Xóa thẻ HTML (<...>) và gom khoảng trắng thừa
def strip_html_tags(text: str) -> str:
    # Input : "<p>Hello <b>NLP</b>   world!</p><br/>" -> "Hello NLP world!"
    return " ".join(re.sub(r"<[^>]+>", " ", text).split())

# [VARIANT D] Chỉ giữ chữ cái & khoảng trắng
def keep_letters_only(text: str) -> str:
    # Input : "User_12: Hello@2026! NLP#1" -> "User Hello NLP"
    return re.sub(r"\s+", " ", re.sub(r"[^a-zA-Z\s]", " ", text)).strip()
```

#### 1.3 Khử lặp ký tự / Khử lặp từ
```python
# [GỐC - SP26] Xóa ký tự lặp liên tiếp (phân biệt hoa/thường)
def remove_consecutive_chars(text: str) -> str:
    # Input : "heyyy!!! I loooove NLP" -> "hey! I love NLP"
    res = []
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    return "".join(res)

# [VARIANT A] Rút gọn ký tự lặp tối đa max_repeat lần ("sooooo" -> "soo")
def limit_consecutive_chars(text: str, max_repeat: int = 2) -> str:
    # Input : "sooooo goooood!!", max_repeat = 2 -> "soo good!!"
    res = []
    for ch in text:
        if len(res) < max_repeat or any(res[-i] != ch for i in range(1, max_repeat + 1)):
            res.append(ch)
    return "".join(res)

# [GỐC - SU26] Xóa từ lặp LIỀN KỀ (ignore case, giữ chữ gốc từ đầu)
def remove_consecutive_words(text: str) -> str:
    # Input : "This this is is a simple simple simple test" -> "This is a simple test"
    res = []
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    return " ".join(res)

# [VARIANT B] Xóa từ trùng TOÀN VĂN BẢN (kể cả không đứng cạnh nhau, ignore case)
def remove_all_duplicate_words(text: str) -> str:
    # Input : "This is a test and this IS fun" -> "This is a test and fun"
    seen, res = set(), []
    for w in text.split():
        key = w.lower()
        if key not in seen:
            seen.add(key)
            res.append(w)
    return " ".join(res)
```

#### 1.4 Biến đổi ký tự trong từ & Quốc tịch $\rightarrow$ Quốc gia
```python
import re

# [GỐC - PDF Q3] Ghép ký tự đầu + cuối của từ >= 3 ký tự (giữ dấu câu dính từ theo .split())
def concat_first_last(text: str) -> list[str]:
    # Input : "xin chao viet nam, chao cac ban" -> ['xn', 'co', 'vt', 'n,', 'co', 'cc', 'bn']
    return [w[0] + w[-1] for w in text.split() if len(w) >= 3]

# [VARIANT A] Ghép 2 ký tự đầu + 2 ký tự cuối của từ >= 4 ký tự (bỏ dấu câu)
def first2_last2_words(text: str) -> list[str]:
    # Input : "Hello, world! cat code." -> ['Helo', 'wold', 'code']
    return [w[:2] + w[-2:] for w in re.findall(r"\b\w+\b", text) if len(w) >= 4]

# [VARIANT B] Nhân đôi nguyên âm và chèn 'l' ở giữa
def double_vowels_with_l(text: str) -> str:
    # Input : "cat" -> "calat"
    return re.sub(r"([aeiouAEIOU])", lambda m: m.group(1) + "l" + m.group(1), text)

# [GỐC - SP24] Chuyển tính từ quốc tịch -> tên quốc gia (bảng ngoại lệ + đuôi 'an')
def convert_nationalities(adjectives: list[str]) -> list[str]:
    # Input : ['Argentinian', 'Australian', ' Canadian', 'Japanese']
    # Output: ['Argentina', 'Australia', 'Canada', 'Japan']
    mapping = {
        "argentinian": "Argentina", "australian": "Australia", "brazilian": "Brazil",
        "british": "Britain", "canadian": "Canada", "chinese": "China",
        "french": "France", "german": "Germany", "indian": "India",
        "japanese": "Japan", "korean": "Korea", "spanish": "Spain", "vietnamese": "Vietnam",
    }
    res = []
    for adj in adjectives:
        clean = adj.strip()
        key = clean.lower()
        if key in mapping:
            res.append(mapping[key])
        elif key.endswith("an") and len(clean) > 2:
            res.append(clean[:-1])
        else:
            res.append(clean)
    return res
```

---

### Nhóm 2: Đếm Điều Kiện, Tần Suất, TF, Bigram & Độ Tương Đồng

#### 2.1 Đếm điều kiện & Đếm tần suất nhiều biến thể
```python
import re
from collections import Counter

# [GỐC - SP26 D Q1] Đếm số từ viết thường HOÀN TOÀN (bóc dấu câu 2 đầu, loại từ chứa số/hoa)
def count_lowercase_words(text: str) -> int:
    # Input : "This product is amazing and works Perfectly."
    # Bước 1: Tách theo khoảng trắng & bóc dấu câu 2 đầu -> ['This', 'product', 'is', ..., 'Perfectly']
    tokens = [w.strip(".,!?;:\"'()") for w in text.split()]
    # Bước 2: Giữ từ thuần chữ cái & toàn bộ viết thường -> ['product', 'is', 'amazing', 'and', 'works']
    # Output: 5
    return sum(1 for w in tokens if w.isalpha() and w.islower())

# [GỐC - FA25/SP26] Trả dict tần suất sắp xếp theo từ A-Z
def count_word_frequency(text: str) -> dict[str, int]:
    # Input : "This phone is great! This phone is fast."
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    # Output: {'fast': 1, 'great': 1, 'is': 2, 'phone': 2, 'this': 2}
    return dict(sorted(Counter(words).items()))

# [VARIANT A] Tìm các từ xuất hiện ĐÚNG 1 LẦN (hapax legomena), giữ thứ tự xuất hiện
def find_hapax_words(text: str) -> list[str]:
    # Input : "Red ball, blue ball, green sky!" -> ['red', 'blue', 'green', 'sky']
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    counts = Counter(words)
    return [w for w in words if counts[w] == 1]

# [VARIANT B] Sắp xếp từ duy nhất theo TẦN SUẤT TĂNG DẦN (hòa -> A-Z)
def sort_unique_by_frequency(text: str) -> list[str]:
    # Input : "Cat dog! cat bird, bird cat." -> ['dog', 'bird', 'cat']
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    return [w for w, _ in sorted(counts.items(), key=lambda item: (item[1], item[0]))]

# [VARIANT C] Top K từ phổ biến nhất theo TẦN SUẤT GIẢM DẦN (hòa -> A-Z)
def top_k_words(text: str, k: int = 3) -> list[tuple[str, int]]:
    # Input : "b a b c a b", k = 2 -> [('b', 3), ('a', 2)]
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:k]

# [VARIANT D] Term Frequency ('word: 0.xx') sắp xếp A-Z
def term_frequency(text: str) -> list[str]:
    # Input : "Apple banana apple orange apple" -> ['apple: 0.60', 'banana: 0.20', 'orange: 0.20']
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    total = len(words)
    if total == 0:
        return []
    counts = Counter(words)
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]

# [VARIANT E] Format chuỗi "<count><word>" ngăn cách bởi dấu phẩy, sort A-Z
def format_word_counts(text: str) -> str:
    # Input : "Banana, apple! Apple and banana?" -> "1and,2apple,2banana"
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    return ",".join(f"{counts[w]}{w}" for w in sorted(counts))
```

#### 2.2 Jaccard, Bigram / N-gram & Độ dài từ
```python
import re
from collections import Counter

# [GỐC - SU26] Jaccard giữa 2 câu ở mức TỪ (word-level)
def jaccard_similarity(s1: str, s2: str) -> float:
    # Input : s1 = "I love NLP", s2 = "I love AI" -> 2 / 4 = 0.5
    set1 = set(re.findall(r"\b[a-z0-9]+\b", s1.lower()))
    set2 = set(re.findall(r"\b[a-z0-9]+\b", s2.lower()))
    union = set1 | set2
    return round(len(set1 & set2) / len(union), 2) if union else 0.0

# [VARIANT A] Jaccard ở mức BIGRAM
def jaccard_bigram_similarity(s1: str, s2: str) -> float:
    # Input : s1 = "a b c", s2 = "a b d" -> 1 / 3 = 0.33
    w1 = re.findall(r"\b[a-z0-9]+\b", s1.lower())
    w2 = re.findall(r"\b[a-z0-9]+\b", s2.lower())
    b1, b2 = set(zip(w1, w1[1:])), set(zip(w2, w2[1:]))
    union = b1 | b2
    return round(len(b1 & b2) / len(union), 2) if union else 0.0

# [GỐC - SP26] Đếm số lượng Unique Bigrams (Variant n-gram tổng quát bên dưới)
def count_unique_bigrams(text: str) -> int:
    # Input : "smart phone with smart features and smart design" -> 7
    words = text.lower().split()
    return len(set(zip(words, words[1:])))

def count_unique_ngrams(text: str, n: int = 2) -> int:
    # Input : "a b c a b c", n = 3 -> 3
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    return len({tuple(words[i : i + n]) for i in range(len(words) - n + 1)}) if len(words) >= n else 0

# [GỐC - SU26] Đếm số từ theo từng độ dài (tăng dần)
def word_length_counts(text: str) -> dict[int, int]:
    # Input : "AI makes language processing easier" -> {2: 1, 5: 1, 6: 1, 8: 1, 10: 1}
    words = re.findall(r"\b\w+\b", text)
    return dict(sorted(Counter(len(w) for w in words).items()))

# [VARIANT B] Gom nhóm danh sách từ theo độ dài
def group_words_by_length(text: str) -> dict[int, list[str]]:
    # Input : "I see dogs and cats" -> {1: ['I'], 3: ['see', 'and'], 4: ['dogs', 'cats']}
    groups: dict[int, list[str]] = {}
    for w in re.findall(r"\b\w+\b", text):
        groups.setdefault(len(w), []).append(w)
    return dict(sorted(groups.items()))

# [VARIANT C] Thống kê số câu & độ dài trung bình của từ
def sentence_word_stats(text: str) -> dict[str, int | float]:
    # Input : "Hi AI! Python is awesome." -> {'sentences': 2, 'avg_word_len': 3.8}
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    words = re.findall(r"[A-Za-z0-9]+", text)
    avg_len = round(sum(len(w) for w in words) / len(words), 2) if words else 0.0
    return {"sentences": len(sentences), "avg_word_len": avg_len}
```

---

### Nhóm 3: Trích Xuất Pattern Với Regex (`re`)

```python
import re
import string

# [GỐC - SP26] Trích xuất Email (Variant FPT email & domain bên dưới)
def extract_emails(text: str) -> list[str]:
    # Input : "Contact support@fpt.com or admin@khoahoc.org." -> ['support@fpt.com', 'admin@khoahoc.org']
    return re.findall(r"[\w.-]+@[\w.-]+\.[a-zA-Z]+", text)

def extract_fpt_emails(text: str) -> list[str]:
    return re.findall(r"\b[\w.-]+@fpt\.edu\.vn\b", text, flags=re.IGNORECASE)

def extract_email_domains(text: str) -> list[str]:
    return re.findall(r"[\w.-]+@([\w.-]+\.[a-zA-Z]+)", text)

# [GỐC - SP26] Trích @username & #hashtag (bỏ @/#, không trùng, giữ thứ tự)
def extract_usernames(text: str) -> list[str]:
    # Input : "Hi @alice, @bob and @alice!" -> ['alice', 'bob']
    return list(dict.fromkeys(re.findall(r"@([A-Za-z0-9]+)", text)))

def extract_hashtags(text: str) -> list[str]:
    # Input : "Learning #Python and #NLP2026! Join #Python." -> ['Python', 'NLP2026']
    return list(dict.fromkeys(re.findall(r"#([A-Za-z0-9]+)", text)))

# [GỐC - SP26] Trích $tag chỉ gồm chữ cái (loại $2025)
def extract_forum_tags(text: str) -> list[str]:
    # Input : "Discussing $AI and $2025 and $DataScience!" -> ['$AI', '$DataScience']
    return re.findall(r"\$[A-Za-z]+\b", text)

# [GỐC - FA25] Từ chỉ gồm chữ + số và có >= 1 chữ số (loại item#4)
def extract_alnum_with_digit(text: str) -> list[str]:
    # Input : "I bought 2apples and 3bananas but item#4 was missing" -> ['2apples', '3bananas']
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]

# [VARIANT] Trích biểu thức số học (5*6+9, 12-3), bỏ số đứng lẻ
def extract_arithmetic_expressions(text: str) -> list[str]:
    # Input : "Compute 5*6+9 and 12-3, ignore 42." -> ['5*6+9', '12-3']
    return re.findall(r"\b\d+(?:[+\-*/]\d+)+\b", text)

# [GỐC - SP26] Job Title Title Case >= 2 từ
def extract_job_titles(text: str) -> list[str]:
    # Input : "Hiring Data Scientist and Junior Developer!" -> ['Data Scientist', 'Junior Developer']
    return re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)

# [GỐC - SP26] Từ Title Case 1 từ (loại AI viết hoa toàn bộ)
def extract_capitalized_words(text: str) -> list[str]:
    # Input : "Apple announces new AI System in California." -> ['Apple', 'System', 'California']
    res = []
    for raw in text.split():
        w = raw.strip(string.punctuation)
        if w and w.isalpha() and w != w.lower() and w[1:] == w[1:].lower():
            res.append(w)
    return res

# [VARIANT] Chỉ lấy viết hoa toàn bộ (AI, NLP, FPT) & Tách camelCase
def extract_all_caps_acronyms(text: str) -> list[str]:
    return re.findall(r"\b[A-Z]{2,}\b", text)

def split_camel_case(text: str) -> list[str]:
    # Input : "trainNLPModel2Fast" -> ['train', 'NLP', 'Model', '2', 'Fast']
    return re.findall(r"[A-Z]+(?=[A-Z][a-z]|\d|\b)|[A-Z]?[a-z]+|\d+", text)

# [REGEX THỰC CHIẾN TỪ SUPER_CHEAT_SHEET] URL, Ngày tháng, Số điện thoại VN
def extract_urls(text: str) -> list[str]:
    # Input : "Docs at https://fpt.edu.vn/nlp, see (https://fpt.edu.vn/nlp)." -> ['https://fpt.edu.vn/nlp']
    raw = re.findall(r"https?://[^\s<>\"']+", text)
    return list(dict.fromkeys(u.rstrip(".,!?;:)]}") for u in raw if u.rstrip(".,!?;:)]}")))

def extract_dates(text: str) -> list[str]:
    # Input : "Exam on 04/12/2026, backup 15-01-2027, invalid 32/13/2026." -> ['04/12/2026', '15-01-2027']
    pat = re.compile(r"\b(?:0[1-9]|[12]\d|3[01])([/-])(?:0[1-9]|1[0-2])\1\d{4}\b")
    return list(dict.fromkeys(m.group(0) for m in pat.finditer(text)))

def extract_phone_numbers(text: str) -> list[str]:
    # Input : "Call 0912-345-678 or 0987654321" -> ['0912345678', '0987654321']
    raw = re.findall(r"(?<!\d)0(?:[ -]?\d){9}(?!\d)", text)
    return list(dict.fromkeys(re.sub(r"[ -]", "", p) for p in raw))
```

---

### Nhóm 4: Lọc Từ, Stopwords, Truy Vấn Câu & Rút Gọn

```python
import re
from collections import Counter

# [GỐC - SP26 C Q2 / nlp301c_mẫu Q2] Lọc các từ tích cực trong pos_list (không trùng, giữ thứ tự)
def extract_positive_words(review: str, pos_list: list[str] | None = None) -> list[str]:
    # Input : "The movie was amazing and the acting was excellent. Amazing story!"
    # Bước 1: Tạo tập tra cứu O(1) -> {'good', 'great', 'excellent', 'amazing', 'fantastic'}
    pos_set = {w.lower() for w in (pos_list or ["good", "great", "excellent", "amazing", "fantastic"])}
    # Bước 2: Tách từ chữ cái lowercase & lọc giữ thứ tự, bỏ trùng
    # Output: ['amazing', 'excellent']
    words = re.findall(r"\b[a-zA-Z]+\b", review.lower())
    return list(dict.fromkeys(w for w in words if w in pos_set))

# [GỐC - FA25 Q2] Lọc các từ dài > min_len (không phân biệt hoa/thường, không trùng, giữ thứ tự)
def extract_long_words(text: str, min_len: int = 5) -> list[str]:
    # Input : "Machine learning is fun, and machine learning improves skills!"
    # Output: ['machine', 'learning', 'improves', 'skills']
    tokens = [w.strip(".,!?;:\"'()") for w in text.lower().split()]
    return list(dict.fromkeys(w for w in tokens if w.isalpha() and len(w) > min_len))

# [GỐC - SP26] Loại stopwords cố định
def extract_keywords(sentence: str, stopwords: list[str]) -> list[str]:
    # Input : sentence = "AI is transforming the world!", stopwords = ['the', 'is'] -> ['ai', 'transforming', 'world']
    stop_set = {s.lower() for s in stopwords}
    cleaned = re.sub(r"[.,!?]", "", sentence.lower())
    return [w for w in cleaned.split() if w not in stop_set]

# [VARIANT] Tách đoạn theo stop words làm dấu phân cách & Giao/Hiệu với tập từ vựng
def split_by_stop_words(text: str, stop_words: list[str]) -> list[str]:
    # Input : "AI and machine learning in healthcare", ["and", "in"] -> ['AI', 'machine learning', 'healthcare']
    pattern = r"\b(?:" + "|".join(re.escape(w) for w in stop_words) + r")\b"
    parts = re.split(pattern, text, flags=re.IGNORECASE)
    return [p.strip(" .,!?:;") for p in parts if p.strip(" .,!?:;")]

def common_words(text: str | list[str], vocab: str | list[str]) -> list[str]:
    # Input : "a text and a vocabulary", "a vocabulary" -> ['a', 'vocabulary'] (hiệu: đổi & thành -)
    w1 = set(text.split() if isinstance(text, str) else text)
    w2 = set(vocab.split() if isinstance(vocab, str) else vocab)
    return sorted(w1 & w2)

# [GỐC - SU26] Tìm câu chứa query (Variant multi-query bên dưới)
def search_sentences(paragraph: str, query: str) -> list[str]:
    # Input : "Python is popular. NLP uses Python! Is Java useful?", "python" -> ['Python is popular.', 'NLP uses Python!']
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    pattern = re.compile(rf"\b{re.escape(query)}\b", re.IGNORECASE)
    return [s for s in sentences if pattern.search(s)]

def search_sentences_multi(paragraph: str, queries: list[str]) -> list[str]:
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    patterns = [re.compile(rf"\b{re.escape(q)}\b", re.IGNORECASE) for q in queries]
    return [s for s in sentences if all(p.search(s) for p in patterns)]

# [GỐC - SU26] Lọc theo Prefix (Variant suffix: .endswith; substring: `p in w.lower()`)
def match_prefix(words: list[str], prefix: str) -> list[str]:
    # Input : ['apple', 'Application', 'apply', 'banana', 'apple'], "app" -> ['apple', 'Application', 'apply']
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    return sorted(matched, key=str.lower)

# [GỐC - SP26] Từ dài nhất mỗi câu (ngắn nhất -> đổi max thành min) & Rút gọn bỏ top n từ
def longest_word_per_sentence(text: str) -> list[str]:
    # Input : "AI is transforming industries. NLP is very powerful!" -> ['transforming', 'powerful']
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    return [max(words, key=len) for s in sentences if (words := re.findall(r"\b[A-Za-z0-9]+\b", s))]

def shorten_text(text: str, n: int) -> str:
    # Input : "The cat and the dog chased the bird", 1 -> "cat and dog chased bird"
    words = re.findall(r"\b\w+\b", text)
    if not words or n <= 0:
        return " ".join(words)
    banned = {w for w, _ in Counter(w.lower() for w in words).most_common(n)}
    return " ".join(w for w in words if w.lower() not in banned)
```

---

### Nhóm 5: Kiểm Tra Logic (`True` / `False`), Sắp Xếp & Mảng 2D

```python
import re
from collections import Counter

# [GỐC - SP26] Spam, Same word usage, Repeated questions
def is_spam(tweet: str, threshold: int = 3) -> bool:
    return any(c > threshold for c in Counter(re.findall(r"\b\w+\b", tweet.lower())).values())

def are_identical_word_usage(s1: str, s2: str) -> bool:
    return Counter(re.findall(r"\b\w+\b", s1.lower())) == Counter(re.findall(r"\b\w+\b", s2.lower()))

def has_repeated_questions(text: str) -> bool:
    questions = [re.sub(r"\s+", " ", q.strip().lower()) for q in re.findall(r"[^.?!]+\?", text)]
    return len(questions) != len(set(questions))

# [GỐC + VARIANTS TÍNH CHẤT CHUỖI] Isogram / Pangram / Palindrome / Anagram / Tautogram / Cân bằng ngoặc
def is_isogram(sentence: str) -> bool:
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    return len(letters) == len(set(letters))

def is_pangram(sentence: str) -> bool:
    return len({ch.lower() for ch in sentence if ch.isascii() and ch.isalpha()}) == 26

def is_palindrome(sentence: str) -> bool:
    chars = [ch.lower() for ch in sentence if ch.isalnum()]
    return chars == chars[::-1]

def is_anagram(s1: str, s2: str) -> bool:
    return Counter(ch.lower() for ch in s1 if ch.isalpha()) == Counter(ch.lower() for ch in s2 if ch.isalpha())

def is_tautogram(text: str) -> bool:
    # Input : "Peter Piper picked pickled peppers!" -> True (mọi từ bắt đầu cùng 1 chữ cái)
    words = re.findall(r"[a-z]+", text.lower())
    return bool(words) and all(w[0] == words[0][0] for w in words)

def are_brackets_balanced(text: str) -> bool:
    # Input : "score = (a[0] + {b * 2})" -> True | "([)]" -> False
    pairs = {")": "(", "]": "[", "}": "{"}
    openers, stack = set(pairs.values()), []
    for ch in text:
        if ch in openers:
            stack.append(ch)
        elif ch in pairs and (not stack or stack.pop() != pairs[ch]):
            return False
    return not stack

# [SẮP XẾP & GOM NHÓM NÂNG CAO]
def group_anagrams(words: list[str]) -> list[list[str]]:
    # Input : ['eat', 'Tea', 'tan', 'ate', 'nat', 'bat'] -> [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
    groups: dict[str, list[str]] = {}
    for w in words:
        low = w.lower()
        groups.setdefault("".join(sorted(low)), []).append(low)
    return sorted((sorted(g) for g in groups.values()), key=lambda g: g[0])

def sort_full_names_by_lastname(names: list[str]) -> list[str]:
    # Input : ['Nguyen Van An', 'Tran Minh Binh', 'Le Thi An'] -> ['Le Thi An', 'Nguyen Van An', 'Tran Minh Binh']
    return sorted(names, key=lambda full: (full.split()[-1].lower(), full.lower()))

# [VALIDATE ĐỊNH DẠNG] IPv4 & Strong Password
def is_valid_ipv4(text: str, forbid_leading_zero: bool = False) -> bool:
    parts = text.strip().split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not (p.isascii() and p.isdigit()) or not (0 <= int(p) <= 255):
            return False
        if forbid_leading_zero and len(p) > 1 and p[0] == "0":
            return False
    return True

def is_valid_strong_password(password: str) -> bool:
    if not password or len(password) < 8 or any(ch.isspace() for ch in password):
        return False
    return (
        any(ch.isupper() for ch in password)
        and any(ch.islower() for ch in password)
        and sum(ch.isdigit() for ch in password) >= 3
        and any(not ch.isalnum() for ch in password)
    )

# [MẢNG 2D & INVERTED INDEX]
def build_word_vowels(words: list[str]) -> list[list[set[str]]]:
    if not words:
        return []
    vowels = set("aeiou")
    items = [(len(w), sum(ch in vowels for ch in w.lower()), w) for w in words]
    max_l, max_v = max(l for l, _, _ in items), max(v for _, v, _ in items)
    table = [[set() for _ in range(max_v + 1)] for _ in range(max_l + 1)]
    for l, v, w in items:
        table[l][v].add(w)
    return table

def build_inverted_index(docs: list[str]) -> dict[str, list[int]]:
    # Input : ["Python NLP", "NLP data!", "Python data Python"] -> {'data': [1, 2], 'nlp': [0, 1], 'python': [0, 2]}
    index: dict[str, set[int]] = {}
    for doc_id, doc in enumerate(docs):
        for w in re.sub(r"[.,!?]", " ", doc.lower()).split():
            index.setdefault(w, set()).add(doc_id)
    return {w: sorted(ids) for w, ids in sorted(index.items())}
```

---

### Nhóm 6: Quy Đổi Các Dạng NLTK / spaCy Sang 100% Pure Stdlib

```python
import re
from collections import Counter

def split_punctuation(text: str) -> list[str]:
    # Thay WordPunctTokenizer: "can't." -> ['can', "'", 't', '.']
    return re.findall(r"\w+|[^\w\s]+", text)

def short_words_freqdist(text: str, max_len: int = 4) -> list[str]:
    # Thay FreqDist: "a a a is is on hello" -> ['a', 'is', 'on']
    short_words = [w for w in re.findall(r"\b[a-zA-Z]+\b", text) if len(w) < max_len]
    return [w for w, _ in Counter(short_words).most_common()]

def extract_pronouns(text: str) -> list[str]:
    # Thay spaCy PRON/PRP: "He told his mom. She was elated" -> ['He', 'She']
    return re.findall(r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b", text, flags=re.IGNORECASE)
```

---

## 3. Công Thức NLP Dự Phòng (Chọn Lọc Từ `super_cheat_sheet` — 100% Stdlib)

> Dùng khi đề thi ra các bài **đo lường / xác suất / vector / đánh giá** theo giáo trình NLP301c Coursera mà **không được import `nltk`, `sklearn`, `numpy`**.

### 3.1 Tỷ lệ phần trăm, Lexical Diversity, Dice & Cosine Similarity
```python
import math
import re
from collections import Counter

# [Đề SU23 Q1] Phần trăm xuất hiện của 1 từ trong chuỗi (hỗ trợ str hoặc list[str])
def percent(word: str, text: str | list[str]) -> float:
    # Input : word = "the", text = "the cat and the dog" -> 2 / 5 * 100 = 40.0
    tokens = re.findall(r"\b\w+\b", text.lower()) if isinstance(text, str) else [str(w).lower() for w in text]
    return round(100.0 * tokens.count(word.lower()) / len(tokens), 2) if tokens else 0.0

# [Coursera Chương 1] Type-Token Ratio (|V| / N): độ đa dạng từ vựng
def lexical_diversity(text: str) -> float:
    # Input : "Code fast, test fast, learn fast!" (4 từ khác nhau / 6 tổng từ) -> 0.6667
    words = re.sub(r"[.,!?]", " ", text.lower()).split()
    return round(len(set(words)) / len(words), 4) if words else 0.0

# [Biến thể Jaccard] Dice Similarity: 2*|A & B| / (|A| + |B|)
def dice_similarity(s1: str, s2: str) -> float:
    # Input : "I love NLP", "I love AI" -> 2*2 / (3+3) = 0.67
    set1 = set(re.findall(r"\b[a-z0-9]+\b", s1.lower()))
    set2 = set(re.findall(r"\b[a-z0-9]+\b", s2.lower()))
    denom = len(set1) + len(set2)
    return round(2 * len(set1 & set2) / denom, 2) if denom else 0.0

# [Thay sklearn Cosine] Cosine Similarity giữa 2 vector tần suất từ (math.sqrt)
def cosine_similarity(sent1: str, sent2: str) -> float:
    # Input : "I love Python and NLP", "I love Python!" -> 3 / (sqrt(5) * sqrt(3)) = 0.7746
    c1 = Counter(re.sub(r"[.,!?]", " ", sent1.lower()).split())
    c2 = Counter(re.sub(r"[.,!?]", " ", sent2.lower()).split())
    dot = sum(c1[w] * c2[w] for w in c1.keys() & c2.keys())
    norm1 = math.sqrt(sum(v * v for v in c1.values()))
    norm2 = math.sqrt(sum(v * v for v in c2.values()))
    return round(dot / (norm1 * norm2), 4) if norm1 and norm2 else 0.0
```

### 3.2 TF-IDF, Laplace Smoothing, Perplexity & Bag-of-Words
```python
import math
import re
from collections import Counter

# [TF-IDF] Từ đặc trưng có TF * log(N / df) cao nhất mỗi tài liệu (hòa -> A-Z)
def top_tfidf_word_per_doc(docs: list[str]) -> list[str]:
    # Input : ["python code python", "java server code", "nlp model code"] -> ['python', 'java', 'model']
    if not docs:
        return []
    tokenized = [re.sub(r"[.,!?]", " ", d.lower()).split() for d in docs]
    n_docs = len(tokenized)
    df: Counter[str] = Counter()
    for words in tokenized:
        df.update(set(words))
    res = []
    for words in tokenized:
        if not words:
            res.append("")
            continue
        tf = Counter(words)
        scored = {w: (c / len(words)) * math.log(n_docs / df[w]) for w, c in tf.items()}
        best_w, _ = min(scored.items(), key=lambda kv: (-kv[1], kv[0]))
        res.append(best_w)
    return res

# [Laplace Smoothing] P(w) = (C(w) + k) / (N + k * |V|)
def laplace_smoothed_prob(word: str, text: str, k: float = 1.0) -> float:
    # Input : word = "ai", text = "Data science uses data and code.", k = 1.0 -> (0+1)/(6+5) = 0.0909
    words = re.sub(r"[.,!?]", " ", text.lower()).split()
    counts = Counter(words)
    denom = len(words) + k * len(counts)
    return round((counts[word.lower()] + k) / denom, 4) if denom else 0.0

# [Bigram Language Model] log2 P(sent) & Perplexity với Add-k smoothing (đệm <s>, </s>)
def bigram_logprob_and_perplexity(corpus_sents: list[str], test_sent: str, k: float = 1.0) -> dict[str, float]:
    # Input : corpus = ["i love nlp", "i love python", "i learn nlp"], test = "i love nlp", k = 1.0
    # Output: {'log2_prob': -6.1699, 'perplexity': 2.913}
    unigrams, bigrams, vocab = Counter(), Counter(), {"</s>"}
    for sent in corpus_sents:
        words = ["<s>"] + re.sub(r"[.,!?]", " ", sent.lower()).split() + ["</s>"]
        vocab.update(w for w in words if w != "<s>")
        unigrams.update(words[:-1])
        bigrams.update(zip(words, words[1:]))
    test_tokens = ["<s>"] + re.sub(r"[.,!?]", " ", test_sent.lower()).split() + ["</s>"]
    v_size = len(vocab)
    log2_prob = sum(
        math.log2((bigrams[(p, c)] + k) / (unigrams[p] + k * v_size))
        for p, c in zip(test_tokens, test_tokens[1:])
    )
    m_steps = len(test_tokens) - 1
    ppl = 2 ** (-log2_prob / m_steps) if m_steps > 0 else 0.0
    return {"log2_prob": round(log2_prob, 4), "perplexity": round(ppl, 4)}

# [BoW Vector & Padding] Binary/Count BoW và Encode + Pad/Truncate theo word2idx
def sentence_to_bow_vector(sentence: str, vocab: list[str]) -> dict[str, list[int]]:
    # Input : sentence = "NLP is great, NLP!", vocab = ['ai', 'great', 'is', 'nlp']
    # Output: {'binary': [0, 1, 1, 1], 'count': [0, 1, 1, 2]}
    counts = Counter(re.sub(r"[.,!?]", " ", sentence.lower()).split())
    return {
        "binary": [1 if counts[w.lower()] > 0 else 0 for w in vocab],
        "count": [counts[w.lower()] for w in vocab],
    }

def encode_and_pad(sentence: str, word2idx: dict[str, int], max_len: int) -> list[int]:
    # Input : "NLP rocks!", {'<PAD>': 0, '<UNK>': 1, 'nlp': 4}, max_len = 4 -> [4, 1, 0, 0]
    pad_id, unk_id = word2idx.get("<PAD>", 0), word2idx.get("<UNK>", 1)
    words = re.sub(r"[.,!?]", " ", sentence.lower()).split()
    ids = [word2idx.get(w, unk_id) for w in words[:max_len]]
    return ids + [pad_id] * (max_len - len(ids))
```

### 3.3 Edit Distance & Các Chỉ Số Đánh Giá (`Accuracy / P / R / F1`, `BLEU-1 / ROUGE-1`)
```python
import re
from collections import Counter

# [Levenshtein DP] Khoảng cách chỉnh sửa tối thiểu (mặc định ins=1, del=1, rep=2; chuẩn 1-1-1 đổi rep_cost=1)
def min_edit_distance(source: str, target: str, ins_cost: int = 1, del_cost: int = 1, rep_cost: int = 2) -> int:
    # Input : "play", "stay", ins=1, del=1, rep=2 -> 4
    m, n = len(source), len(target)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        dp[i][0] = i * del_cost
    for j in range(1, n + 1):
        dp[0][j] = j * ins_cost
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            sub = 0 if source[i - 1] == target[j - 1] else rep_cost
            dp[i][j] = min(dp[i - 1][j] + del_cost, dp[i][j - 1] + ins_cost, dp[i - 1][j - 1] + sub)
    return dp[m][n]

# [Đánh giá phân loại nhị phân] Accuracy, Precision, Recall, F1 cho lớp 1
def binary_classification_metrics(y_true: list[int], y_pred: list[int]) -> dict[str, float]:
    # Input : y_true = [1, 1, 0, 1, 0, 0], y_pred = [1, 0, 0, 1, 1, 0]
    # Output: {'accuracy': 0.6667, 'precision': 0.6667, 'recall': 0.6667, 'f1': 0.6667}
    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)
    acc = (tp + tn) / len(y_true) if y_true else 0.0
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    return {"accuracy": round(acc, 4), "precision": round(prec, 4), "recall": round(rec, 4), "f1": round(f1, 4)}

# [BLEU-1 / ROUGE-1] Unigram overlap (cắt trần theo Counter reference)
def unigram_bleu_rouge_f1(candidate: str, reference: str) -> dict[str, float]:
    # Input : candidate = "the the the cat", reference = "the cat sat"
    # Output: {'precision': 0.5, 'recall': 0.6667, 'f1': 0.5714}
    cand_w = re.sub(r"[.,!?]", " ", candidate.lower()).split()
    ref_w = re.sub(r"[.,!?]", " ", reference.lower()).split()
    c_cand, c_ref = Counter(cand_w), Counter(ref_w)
    overlap = sum(min(c_cand[w], c_ref[w]) for w in c_cand.keys() & c_ref.keys())
    prec = overlap / len(cand_w) if cand_w else 0.0
    rec = overlap / len(ref_w) if ref_w else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    return {"precision": round(prec, 4), "recall": round(rec, 4), "f1": round(f1, 4)}
```

---

## 4. Regex 4 Trục Cốt Lõi & Các Mẫu Hay Gặp

| Ký hiệu | Ý nghĩa | Ghi nhớ nhanh |
| :--- | :--- | :--- |
| `\b` | Word boundary | Khớp trọn từ `\bpython\b`, tránh dính chuỗi con |
| `\d` / `\D` | Chữ số / Không phải số | `\d{2}` đúng 2 chữ số; `\d+` nhiều chữ số |
| `\w` / `\s` | `[A-Za-z0-9_]` / khoảng trắng | `re.sub(r"\s+", " ", text).strip()` |
| `(...)` vs `(?:...)` | Capture vs Non-capture | `re.findall` chỉ trả phần trong `(...)`! Dùng `(?:...)` khi gom nhóm lặp hoặc OR |
| `^` và `$` | Đầu chuỗi & Cuối chuỗi | Kiểm tra toàn bộ chuỗi khớp mẫu |

- **Chuỗi chứa ít nhất 3 chữ số (PDF Q1.1):** `r"^(?:.*\d){3,}"` *(hoặc `sum(c.isdigit() for c in s) >= 3`)*
- **Bắt đầu 1 chữ thường, kết thúc bằng 2 chữ số hoặc 3 nguyên âm (PDF Q1.2):** `r"^[a-z].*(?:\d{2}|[aeiouAEIOU]{3})$"`
- **Biểu thức số học (`5*6+9`, `12-3`):** `r"\b\d+(?:[+\-*/]\d+)+\b"`

---

## 5. Bẫy Kinh Điển Cần Tránh Trong Phòng Thi

1. **Dấu câu dính vào từ:** đối chiếu kỹ Output mẫu của đề (nếu đề mẫu ra `'n,'` từ `'nam,'` như câu PDF Q3 thì dùng `.split()`; nếu đề nói *"ignore punctuation"* thì dùng `re.findall(r"\b\w+\b", text)`).
2. **Đặt tên folder/file:** **KHÔNG** thêm tên/MSSV trừ khi đề thi viết rõ bắt buộc thêm.
3. **Thư viện:** Chỉ dùng Python Standard Library trong `Q1.py..Q4.py`!
4. **Mảng 2 chiều:** `[[set() for _ in range(cols)] for _ in range(rows)]` (không dùng `*`).
5. **`.split()` vs `.split(" ")`:** Luôn dùng `.split()` (không đối số) để tránh sinh chuỗi rỗng `""`.
