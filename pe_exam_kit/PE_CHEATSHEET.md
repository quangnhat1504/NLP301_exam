# NLP301c PE — Cheat Sheet Phòng Thi (100% Python Standard Library)

> **Quy định FPTU Đà Nẵng:** Chỉ dùng thư viện chuẩn (`re`, `string`, `math`, `collections`, `itertools`). **CẤM `nltk`, `spacy`, `numpy`, `pandas`, `scikit-learn` trong `Q1.py..Q4.py`!**  
> **Mẹo tìm nhanh (`Ctrl+F`):** Mọi hàm đều có `# Search:` (từ khóa tiếng Anh + tiếng Việt), `# Input  :`, `# Bước   :` và `# Output :` tách dòng rõ ràng.

---

## 0. Mục Lục Tra Nhanh (`Ctrl+F`)

| Bạn muốn tìm gì (`Ctrl+F`) | Nhảy tới mục |
| :--- | :--- |
| `sentence case`, `title case`, `lowercase`, `khoảng trắng` | Mục 2 — Nhóm 1.1 |
| `xóa số`, `digits`, `mask`, `html`, `xóa dấu câu`, `remove_punctuation`, `chỉ giữ chữ` | Mục 2 — Nhóm 1.2 |
| `lặp liên tiếp`, `consecutive`, `trùng lặp` | Mục 2 — Nhóm 1.3 |
| `đầu cuối`, `first2_last2`, `nguyên âm`, `quốc tịch` | Mục 2 — Nhóm 1.4 |
| `lowercase words`, `vowels`, `consonants`, `tần suất`, `frequency`, `giữ hoa thường`, `hapax`, `term frequency`, `2apple` | Mục 2 — Nhóm 2.1 |
| `jaccard`, `bigram`, `n-gram`, `độ dài từ`, `avg_word_len` | Mục 2 — Nhóm 2.2 |
| `email`, `username`, `hashtag`, `$tag`, `alnum`, `biểu thức`, `job title`, `Title Case`, `camelCase`, `url`, `date`, `phone` | Mục 2 — Nhóm 3 |
| `positive words`, `từ dài`, `stopwords`, `common_words`, `search_sentences`, `prefix`, `longest word`, `shorten` | Mục 2 — Nhóm 4 |
| `spam`, `same word usage`, `repeated question`, `isogram`, `pangram`, `palindrome`, `anagram`, `tautogram`, `ngoặc` | Mục 2 — Nhóm 5.1 |
| `sort`, `lastname`, `ipv4`, `password`, `word_vowels`, `word_nonvowels`, `inverted index` | Mục 2 — Nhóm 5.2 |
| `split_punctuation`, `WordPunct`, `FreqDist`, `đại từ`, `pronouns` | Mục 2 — Nhóm 6 |
| `percent`, `lexical diversity`, `dice`, `cosine`, `tfidf`, `laplace`, `perplexity`, `bow`, `pad`, `edit distance`, `f1`, `bleu` | Mục 3 |

---

## 1. Quy Luật Chung Của Các Đề Gần Đây (FA25 $\rightarrow$ SP26 $\rightarrow$ SU26)

| Câu | Điểm | Dạng bài thường gặp nhất | Tên hàm hay gặp trong đề |
| :---: | :---: | :--- | :--- |
| **Q1** | **2đ** | Làm sạch chuỗi, đếm từ, xóa chữ số, Jaccard, trích Email | `normalize_sentence_case`, `clean_system_log`, `count_word_frequency`, `count_lowercase_words`, `jaccard_similarity`, `extract_emails` |
| **Q2** | **2đ** | Khử lặp liên tiếp, Term Frequency, Bigram, lọc từ tích cực / từ dài | `remove_consecutive_words`, `remove_consecutive_chars`, `term_frequency`, `count_unique_bigrams`, `extract_usernames`, `extract_positive_words`, `extract_long_words` |
| **Q3** | **3đ** | Regex có điều kiện chặt hoặc đếm nhóm/tách câu | `word_length_counts`, `search_sentences`, `is_spam`, `extract_forum_tags`, `extract_capitalized_words`, `extract_job_titles`, `extract_alnum_with_digit` |
| **Q4** | **3đ** | Logic nhiều edge-case, lọc từ khóa stopwords, mảng 2D, công thức NLP | `is_valid_ipv4`, `match_prefix`, `extract_keywords`, `are_identical_word_usage`, `has_repeated_questions`, `longest_word_per_sentence`, `is_isogram`, `build_word_vowels` |

---

## 2. Bộ Hàm Chuẩn & Biến Thể Theo Từng Nhóm Câu Hỏi

### Nhóm 1: Làm Sạch & Biến Đổi Chuỗi

#### 1.1 Chuẩn hóa khoảng trắng + Sentence case / Title case / Nhiều câu
```python
import re

# [GỐC - SU26] Chuẩn hóa khoảng trắng và chuyển về Sentence case cả chuỗi
# Search: sentence case, khoang trang, strip, capitalize
def normalize_sentence_case(text: str) -> str:
    # Input  : "   nATURAL     LANGUAGE     PROCESSING is FUN."
    # Bước 1 : Gộp nhiều khoảng trắng thành 1 dấu cách, cắt 2 đầu -> "nATURAL LANGUAGE PROCESSING is FUN."
    cleaned = re.sub(r"\s+", " ", text).strip()
    # Bước 2 : Viết hoa chữ đầu tiên, tất cả phần sau thành chữ thường
    # Output : "Natural language processing is fun."
    return cleaned.capitalize()

# [VARIANT] Đổi từng câu riêng biệt thành Sentence case (khi chuỗi có nhiều câu . ! ?)
# Search: multi sentence case, chuan hoa tung cau
def normalize_multi_sentences(text: str) -> str:
    # Input  : "  hello   WORLD.  how ARE you?  fine! "
    # Bước 1 : Tách từng câu giữ dấu . ! ?, gom khoảng trắng rồi .capitalize() mỗi câu
    #          -> ['Hello world.', 'How are you?', 'Fine!']
    parts = [re.sub(r"\s+", " ", s).strip().capitalize() for s in re.findall(r"[^.!?]+[.!?]?", text) if s.strip()]
    # Bước 2 : Nối các câu lại bằng 1 dấu cách
    # Output : "Hello world. How are you? Fine!"
    return " ".join(parts)

# [VARIANT] Đổi toàn bộ sang chữ thường và xóa khoảng trắng thừa (Đề kỳ trước Q1)
# Search: lowercase, chu thuong, khoang trang thua
def normalize_lowercase_spaces(text: str) -> str:
    # Input  : "   NLP   is   Fun!  "
    # Bước 1 : Hạ chữ thường toàn bộ rồi .split() để cắt bỏ mọi khoảng trắng thừa
    # Bước 2 : Nối các từ lại bằng đúng 1 dấu cách
    # Output : "nlp is fun!"
    return " ".join(text.lower().split())

# [VARIANT] Title Case từng từ (chữ cái đầu mỗi từ viết hoa)
# Search: title case, viet hoa chu dau moi tu
def normalize_title_case(text: str) -> str:
    # Input  : "   nATURAL   language   PROCESSING  "
    # Bước 1 : .split() tách bỏ khoảng trắng thừa -> ['nATURAL', 'language', 'PROCESSING']
    # Bước 2 : .capitalize() từng từ -> ['Natural', 'Language', 'Processing']
    # Output : "Natural Language Processing"
    return " ".join(w.capitalize() for w in text.split())
```

#### 1.2 Xóa / Thay thế chữ số, dấu câu, HTML & ký tự đặc biệt
```python
import re
import string

# [VARIANT - Đề kỳ trước Q1] Xóa toàn bộ dấu câu giữ liền chữ (isn't -> isnt, KHÔNG thay bằng dấu cách!)
# Search: xoa dau cau, remove_punctuation, punctuation, isnt
def remove_punctuation(text: str) -> str:
    # Input  : "Hello! This is a NLP practical exam, isn't it?"
    # Bước 1 : Tạo bảng dịch xóa thẳng mọi ký tự trong string.punctuation (kể cả dấu ')
    trans = str.maketrans("", "", string.punctuation)
    # Bước 2 : Áp dụng .translate(trans) -> "Hello This is a NLP practical exam isnt it"
    # Output : "Hello This is a NLP practical exam isnt it"
    return text.translate(trans)

# [GỐC - SP26] Xóa toàn bộ chữ số (kể cả số dính vào chữ như Error404)
# Search: xoa so, remove digits, system log, timestamps
def clean_system_log(text: str) -> str:
    # Input  : "Error404 occurred at 10:45 on server123"
    # Bước 1 : Xóa mọi chữ số \d+ -> "Error occurred at : on server"
    no_digits = re.sub(r"\d+", "", text)
    # Bước 2 : Gom nhiều khoảng trắng thành 1 dấu cách & strip 2 đầu
    # Output : "Error occurred at : on server"
    return re.sub(r"\s+", " ", no_digits).strip()

# [VARIANT] Chỉ xóa số ĐỨNG RIÊNG LẺ (giữ nguyên 'Error404', 'server123')
# Search: xoa so rieng le, standalone numbers
def remove_standalone_numbers(text: str) -> str:
    # Input  : "Error404 occurred at 10 and 45 on server123"
    # Bước 1 : \b\d+\b chỉ khớp số đứng độc lập (10, 45), bỏ qua số dính chữ
    # Bước 2 : Gom khoảng trắng thừa -> "Error404 occurred at and on server123"
    # Output : "Error404 occurred at and on server123"
    return re.sub(r"\s+", " ", re.sub(r"\b\d+\b", "", text)).strip()

# [VARIANT] Che (mask) từng chữ số bằng ký tự '*' hoặc '#'
# Search: mask digits, che so, an so
def mask_digits(text: str, mask_char: str = "*") -> str:
    # Input  : text = "Order 1234 paid at 09:30", mask_char = "*"
    # Bước 1 : Thay mỗi chữ số \d bằng mask_char
    # Output : "Order **** paid at **:**"
    return re.sub(r"\d", mask_char, text)

# [VARIANT] Xóa thẻ HTML (<...>) và gom khoảng trắng thừa
# Search: html tags, xoa the html
def strip_html_tags(text: str) -> str:
    # Input  : "<p>Hello <b>NLP</b>   world!</p><br/>"
    # Bước 1 : Thay mọi cụm <...> bằng dấu cách -> " Hello  NLP    world!  "
    # Bước 2 : .split() + " ".join(...) để chuẩn hóa khoảng trắng
    # Output : "Hello NLP world!"
    return " ".join(re.sub(r"<[^>]+>", " ", text).split())

# [VARIANT] Xóa số và ký tự đặc biệt, chỉ giữ chữ cái và khoảng trắng
# Search: chi giu chu cai, keep letters only, remove symbols
def keep_letters_only(text: str) -> str:
    # Input  : "User_12: Hello@2026! NLP#1"
    # Bước 1 : Thay mọi ký tự không phải chữ cái/khoảng trắng bằng dấu cách -> "User     Hello      NLP  "
    # Bước 2 : Gom khoảng trắng thừa & strip
    # Output : "User Hello NLP"
    return re.sub(r"\s+", " ", re.sub(r"[^a-zA-Z\s]", " ", text)).strip()
```

#### 1.3 Khử lặp ký tự / Khử lặp từ
```python
# [GỐC - SP26] Xóa ký tự lặp LIỀN KỀ (phân biệt hoa/thường)
# Search: ky tu lap lien tiep, consecutive chars
def remove_consecutive_chars(text: str) -> str:
    # Input  : "heyyy!!! I loooove NLP"
    # Bước 1 : Dùng stack list `res`; chỉ append nếu ký tự khác phần tử cuối res[-1]
    res = []
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    # Output : "hey! I love NLP"
    return "".join(res)

# [VARIANT] Rút gọn ký tự lặp tối đa max_repeat lần ("sooooo" -> "soo")
# Search: gioi han ky tu lap, limit repetition
def limit_consecutive_chars(text: str, max_repeat: int = 2) -> str:
    # Input  : text = "sooooo goooood!!", max_repeat = 2
    # Bước 1 : Chỉ bỏ qua nếu max_repeat ký tự cuối trong `res` đều đã bằng `ch`
    res = []
    for ch in text:
        if len(res) < max_repeat or any(res[-i] != ch for i in range(1, max_repeat + 1)):
            res.append(ch)
    # Output : "soo good!!"
    return "".join(res)

# [GỐC - SU26] Xóa từ lặp LIỀN KỀ (không phân biệt hoa/thường, giữ chữ gốc của từ đầu)
# Search: tu lap lien tiep, consecutive words
def remove_consecutive_words(text: str) -> str:
    # Input  : "This this is is a simple simple simple test"
    # Bước 1 : Tách từ theo .split(); so sánh w.lower() với res[-1].lower()
    res = []
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    # Output : "This is a simple test"
    return " ".join(res)

# [VARIANT] Xóa từ trùng TOÀN VĂN BẢN (kể cả không đứng cạnh nhau, giữ từ đầu tiên)
# Search: xoa tu trung toan van ban, deduplicate words
def remove_all_duplicate_words(text: str) -> str:
    # Input  : "This is a test and this IS fun"
    # Bước 1 : Dùng set `seen` lưu bản lowercase đã gặp; chưa gặp thì giữ nguyên từ gốc
    seen, res = set(), []
    for w in text.split():
        key = w.lower()
        if key not in seen:
            seen.add(key)
            res.append(w)
    # Output : "This is a test and fun"
    return " ".join(res)
```

#### 1.4 Biến đổi ký tự trong từ & Quốc tịch $\rightarrow$ Quốc gia
```python
import re

# [GỐC - PDF Q3] Ghép ký tự đầu + cuối của từ >= 3 ký tự (dùng .split(), giữ dấu câu dính từ theo mẫu PDF)
# Search: ky tu dau cuoi, concat first last
def concat_first_last(text: str) -> list[str]:
    # Input  : "xin chao viet nam, chao cac ban"
    # Bước 1 : .split() -> ['xin', 'chao', 'viet', 'nam,', 'chao', 'cac', 'ban']
    # Bước 2 : Với từ len >= 3, lấy w[0] + w[-1] ('nam,' -> 'n,')
    # Output : ['xn', 'co', 'vt', 'n,', 'co', 'cc', 'bn']
    return [w[0] + w[-1] for w in text.split() if len(w) >= 3]

# [VARIANT] Ghép 2 ký tự đầu + 2 ký tự cuối của từ >= 4 ký tự (đã bỏ dấu câu)
# Search: 2 ky tu dau cuoi, first2_last2
def first2_last2_words(text: str) -> list[str]:
    # Input  : "Hello, world! cat code."
    # Bước 1 : Tách từ bỏ dấu câu -> ['Hello', 'world', 'cat', 'code']
    # Bước 2 : Bỏ 'cat' (len=3 < 4), còn lại lấy w[:2] + w[-2:]
    # Output : ['Helo', 'wold', 'code']
    return [w[:2] + w[-2:] for w in re.findall(r"\b\w+\b", text) if len(w) >= 4]

# [VARIANT] Nhân đôi nguyên âm và chèn chữ 'l' ở giữa
# Search: nhan doi nguyen am, double vowels
def double_vowels_with_l(text: str) -> str:
    # Input  : "cat"
    # Bước 1 : Thay mỗi nguyên âm v (a,e,i,o,u,A,E,I,O,U) bằng v + "l" + v ('a' -> 'ala')
    # Output : "calat"
    return re.sub(r"([aeiouAEIOU])", lambda m: m.group(1) + "l" + m.group(1), text)

# [GỐC - SP24] Chuyển tính từ quốc tịch sang tên quốc gia (xử lý khoảng trắng & ngoại lệ)
# Search: quoc tich, nationality, country
def convert_nationalities(adjectives: list[str]) -> list[str]:
    # Input  : ['Argentinian', 'Australian', ' Canadian', 'Japanese']
    # Bước 1 : Tạo bảng mapping chữ thường cho các quốc gia phổ biến / ngoại lệ
    mapping = {
        "argentinian": "Argentina", "australian": "Australia", "brazilian": "Brazil",
        "british": "Britain", "canadian": "Canada", "chinese": "China",
        "french": "France", "german": "Germany", "indian": "India",
        "japanese": "Japan", "korean": "Korea", "spanish": "Spain", "vietnamese": "Vietnam",
    }
    res = []
    # Bước 2 : Strip khoảng trắng, tra bảng mapping; nếu không có mà kết thúc bằng 'an' thì cắt 'n'
    for adj in adjectives:
        clean = adj.strip()
        key = clean.lower()
        if key in mapping:
            res.append(mapping[key])
        elif key.endswith("an") and len(clean) > 2:
            res.append(clean[:-1])
        else:
            res.append(clean)
    # Output : ['Argentina', 'Australia', 'Canada', 'Japan']
    return res
```

---

### Nhóm 2: Đếm Điều Kiện, Tần Suất, TF, Bigram & Độ Tương Đồng

#### 2.1 Đếm điều kiện & Đếm tần suất nhiều biến thể
```python
import re
from collections import Counter

# [GỐC - SP26 D Q1] Đếm số từ viết thường HOÀN TOÀN (loại từ chứa số hoặc chữ hoa)
# Search: dem tu viet thuong, count lowercase words
def count_lowercase_words(text: str) -> int:
    # Input  : "This product is amazing and works Perfectly."
    # Bước 1 : Tách khoảng trắng & bóc dấu câu 2 đầu -> ['This', 'product', 'is', 'amazing', 'and', 'works', 'Perfectly']
    tokens = [w.strip(".,!?;:\"'()") for w in text.split()]
    # Bước 2 : Đếm các từ thỏa w.isalpha() (không chứa số/ký tự lạ) và w.islower()
    # Output : 5
    return sum(1 for w in tokens if w.isalpha() and w.islower())

# [VARIANT - Đề kỳ trước Q2] Đếm số nguyên âm (Vowels) và phụ âm (Consonants) trong chuỗi
# Search: vowels, consonants, nguyen am, phu am, count_vowels_consonants
def count_vowels_consonants(text: str) -> tuple[int, int]:
    # Input  : "Machine Learning"
    # Bước 1 : Chỉ giữ các ký tự chữ cái (bỏ dấu cách, số, dấu câu) & hạ chữ thường -> 15 chữ cái
    vowels = set("aeiou")
    letters = [ch.lower() for ch in text if ch.isalpha()]
    # Bước 2 : Đếm nguyên âm (6), phần còn lại là phụ âm (15 - 6 = 9)
    v_cnt = sum(1 for ch in letters if ch in vowels)
    c_cnt = len(letters) - v_cnt
    # Output : (6, 9)  # Khi in theo đề: print(f"Vowels: {v_cnt}\nConsonants: {c_cnt}")
    return v_cnt, c_cnt

# [GỐC - FA25/SP26] Đếm tần suất từ (ignore case, bỏ dấu câu), trả dict sắp xếp A-Z
# Search: tan suat tu, word frequency, dict A-Z
def count_word_frequency(text: str) -> dict[str, int]:
    # Input  : "This phone is great! This phone is fast."
    # Bước 1 : Hạ chữ thường & tách từ alphanumeric -> ['this', 'phone', 'is', 'great', 'this', 'phone', 'is', 'fast']
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    # Bước 2 : Đếm bằng Counter rồi sort key tăng dần A-Z
    # Output : {'fast': 1, 'great': 1, 'is': 2, 'phone': 2, 'this': 2}
    return dict(sorted(Counter(words).items()))

# [VARIANT - Đề kỳ trước Q2] Đếm từ GIỮ NGUYÊN hoa/thường gốc, sắp giảm dần (hòa -> giữ thứ tự xuất hiện)
# Search: giu nguyen hoa thuong, most_common, occurrences, dem tu giam dan
def count_words_preserve_case_desc(text: str) -> list[tuple[str, int]]:
    # Input  : "NLP is fun. NLP helps in text processing. NLP is widely used."
    # Bước 1 : Tách từ bỏ dấu câu nhưng KHÔNG .lower() -> ['NLP', 'is', 'fun', 'NLP', ...]
    words = re.findall(r"\b\w+\b", text)
    # Bước 2 : Counter.most_common() tự xếp giảm dần theo tần suất và giữ thứ tự xuất hiện khi hòa
    # Output : [('NLP', 3), ('is', 2), ('fun', 1), ('helps', 1), ('in', 1), ('text', 1), ('processing', 1), ('widely', 1), ('used', 1)]
    return Counter(words).most_common()

# [VARIANT] Tìm các từ xuất hiện ĐÚNG 1 LẦN (hapax legomena), giữ thứ tự xuất hiện
# Search: xuat hien 1 lan, hapax, unique once
def find_hapax_words(text: str) -> list[str]:
    # Input  : "Red ball, blue ball, green sky!"
    # Bước 1 : Hạ chữ thường & tách từ -> ['red', 'ball', 'blue', 'ball', 'green', 'sky']
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    # Bước 2 : Đếm tần suất bằng Counter, chỉ giữ những từ có counts[w] == 1
    counts = Counter(words)
    # Output : ['red', 'blue', 'green', 'sky']
    return [w for w in words if counts[w] == 1]

# [VARIANT] Sắp xếp các từ duy nhất theo TẦN SUẤT TĂNG DẦN (nếu bằng nhau -> A-Z)
# Search: sap xep tan suat tang dan, sort by frequency asc
def sort_unique_by_frequency(text: str) -> list[str]:
    # Input  : "Cat dog! cat bird, bird cat."
    # Bước 1 : Đếm tần suất -> {'cat': 3, 'dog': 1, 'bird': 2}
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    # Bước 2 : Sort theo tuple (tần suất tăng dần, chữ cái A-Z)
    # Output : ['dog', 'bird', 'cat']
    return [w for w, _ in sorted(counts.items(), key=lambda item: (item[1], item[0]))]

# [VARIANT] Lấy Top K từ phổ biến nhất theo TẦN SUẤT GIẢM DẦN (hòa -> A-Z)
# Search: top k tu, tan suat giam dan, most common
def top_k_words(text: str, k: int = 3) -> list[tuple[str, int]]:
    # Input  : text = "b a b c a b", k = 2
    # Bước 1 : Đếm tần suất -> {'b': 3, 'a': 2, 'c': 1}
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    # Bước 2 : Sort theo (-tần suất, chữ cái A-Z) rồi cắt [:k]
    # Output : [('b', 3), ('a', 2)]
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:k]

# [GỐC - SU26] Term Frequency ('word: 0.xx') sắp xếp A-Z, làm tròn 2 chữ số
# Search: term frequency, tf, ti le tu
def term_frequency(text: str) -> list[str]:
    # Input  : "Apple banana apple orange apple"
    # Bước 1 : Tách từ lowercase -> ['apple', 'banana', 'apple', 'orange', 'apple'] (total = 5)
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    total = len(words)
    if total == 0:
        return []
    # Bước 2 : Đếm & format f"{w}: {counts[w] / total:.2f}" theo thứ tự sorted(counts)
    counts = Counter(words)
    # Output : ['apple: 0.60', 'banana: 0.20', 'orange: 0.20']
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]

# [VARIANT] Format chuỗi "<count><word>" ngăn cách bởi dấu phẩy, sort A-Z
# Search: format word counts, 2apple, noi chuoi tan suat
def format_word_counts(text: str) -> str:
    # Input  : "Banana, apple! Apple and banana?"
    # Bước 1 : Đếm tần suất -> {'banana': 2, 'apple': 2, 'and': 1}
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    # Bước 2 : Duyệt A-Z & ghép thành "<số><từ>"
    # Output : "1and,2apple,2banana"
    return ",".join(f"{counts[w]}{w}" for w in sorted(counts))
```

#### 2.2 Jaccard, Bigram / N-gram & Độ dài từ
```python
import re
from collections import Counter

# [GỐC - SU26] Jaccard Similarity giữa 2 câu ở mức TỪ (word-level)
# Search: jaccard, do tuong dong 2 cau
def jaccard_similarity(s1: str, s2: str) -> float:
    # Input  : s1 = "I love NLP", s2 = "I love AI"
    # Bước 1 : Tạo 2 tập từ duy nhất lowercase -> {'i', 'love', 'nlp'} và {'i', 'love', 'ai'}
    set1 = set(re.findall(r"\b[a-z0-9]+\b", s1.lower()))
    set2 = set(re.findall(r"\b[a-z0-9]+\b", s2.lower()))
    # Bước 2 : Giao có 2 phần tử ('i', 'love'), Hợp có 4 phần tử -> 2 / 4 = 0.5
    union = set1 | set2
    # Output : 0.5
    return round(len(set1 & set2) / len(union), 2) if union else 0.0

# [VARIANT] Jaccard Similarity ở mức BIGRAM (cặp 2 từ liên tiếp)
# Search: jaccard bigram, do tuong dong bigram
def jaccard_bigram_similarity(s1: str, s2: str) -> float:
    # Input  : s1 = "a b c", s2 = "a b d"
    # Bước 1 : Tạo tập bigram -> {('a','b'), ('b','c')} và {('a','b'), ('b','d')}
    w1 = re.findall(r"\b[a-z0-9]+\b", s1.lower())
    w2 = re.findall(r"\b[a-z0-9]+\b", s2.lower())
    b1, b2 = set(zip(w1, w1[1:])), set(zip(w2, w2[1:]))
    # Bước 2 : Giao có 1, Hợp có 3 -> 1 / 3 = 0.33
    union = b1 | b2
    # Output : 0.33
    return round(len(b1 & b2) / len(union), 2) if union else 0.0

# [GỐC - SP26] Đếm số lượng Unique Bigrams
# Search: unique bigrams, dem bigram
def count_unique_bigrams(text: str) -> int:
    # Input  : "smart phone with smart features and smart design"
    # Bước 1 : Tách từ lowercase -> ['smart', 'phone', 'with', 'smart', 'features', 'and', 'smart', 'design']
    words = text.lower().split()
    # Bước 2 : Ghép cặp liền kề bằng zip(words, words[1:]) và đưa vào set khử trùng
    # Output : 7
    return len(set(zip(words, words[1:])))

# [VARIANT] Đếm số lượng Unique N-grams tổng quát (n=2: bigram, n=3: trigram)
# Search: n-gram, trigram, unique ngrams
def count_unique_ngrams(text: str, n: int = 2) -> int:
    # Input  : text = "a b c a b c", n = 3
    # Bước 1 : Tách từ -> ['a', 'b', 'c', 'a', 'b', 'c']
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    if len(words) < n:
        return 0
    # Bước 2 : Trượt cửa sổ độ dài n -> {('a','b','c'), ('b','c','a'), ('c','a','b')}
    # Output : 3
    return len({tuple(words[i : i + n]) for i in range(len(words) - n + 1)})

# [GỐC - SU26] Đếm số từ theo từng độ dài (tăng dần)
# Search: word length counts, dem do dai tu
def word_length_counts(text: str) -> dict[int, int]:
    # Input  : "AI makes language processing easier"
    # Bước 1 : Tách từ bỏ dấu câu -> ['AI', 'makes', 'language', 'processing', 'easier'] (độ dài: 2, 5, 8, 10, 6)
    words = re.findall(r"\b\w+\b", text)
    # Bước 2 : Đếm len(w) bằng Counter và sort theo độ dài tăng dần
    # Output : {2: 1, 5: 1, 6: 1, 8: 1, 10: 1}
    return dict(sorted(Counter(len(w) for w in words).items()))

# [VARIANT] Gom nhóm danh sách các từ theo độ dài
# Search: gom nhom do dai tu, group words by length
def group_words_by_length(text: str) -> dict[int, list[str]]:
    # Input  : "I see dogs and cats"
    # Bước 1 : Duyệt từng từ, đưa vào groups[len(w)] bằng .setdefault()
    groups: dict[int, list[str]] = {}
    for w in re.findall(r"\b\w+\b", text):
        groups.setdefault(len(w), []).append(w)
    # Output : {1: ['I'], 3: ['see', 'and'], 4: ['dogs', 'cats']}
    return dict(sorted(groups.items()))

# [VARIANT] Thống kê số câu và độ dài trung bình của từ
# Search: avg word length, do dai trung binh, so cau
def sentence_word_stats(text: str) -> dict[str, int | float]:
    # Input  : "Hi AI! Python is awesome."
    # Bước 1 : Tách câu theo [.!?]+ -> ['Hi AI', 'Python is awesome'] (2 câu)
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    # Bước 2 : Tách từ chữ-số -> ['Hi', 'AI', 'Python', 'is', 'awesome'] (tổng 19 ký tự / 5 từ = 3.8)
    words = re.findall(r"[A-Za-z0-9]+", text)
    avg_len = round(sum(len(w) for w in words) / len(words), 2) if words else 0.0
    # Output : {'sentences': 2, 'avg_word_len': 3.8}
    return {"sentences": len(sentences), "avg_word_len": avg_len}
```

---

### Nhóm 3: Trích Xuất Pattern Với Regex (`re`)

```python
import re
import string

# [GỐC - SP26] Trích xuất tất cả Email hợp lệ (giữ thứ tự)
# Search: email, extract_emails
def extract_emails(text: str) -> list[str]:
    # Input  : "Contact support@fpt.com or admin@khoahoc.org."
    # Bước 1 : Khớp <tên_chữ_số_._->@<domain>.<đuôi_chữ>
    # Output : ['support@fpt.com', 'admin@khoahoc.org']
    return re.findall(r"[\w.-]+@[\w.-]+\.[a-zA-Z]+", text)

# [VARIANT] Chỉ trích xuất Email thuộc domain FPT (@fpt.edu.vn)
# Search: fpt email, domain fpt
def extract_fpt_emails(text: str) -> list[str]:
    # Input  : "Mail a@gmail.com or sv@fpt.edu.vn"
    # Bước 1 : Khớp email có đuôi cố định @fpt.edu.vn (bỏ qua hoa/thường)
    # Output : ['sv@fpt.edu.vn']
    return re.findall(r"\b[\w.-]+@fpt\.edu\.vn\b", text, flags=re.IGNORECASE)

# [VARIANT] Chỉ trích xuất phần tên miền (domain) đứng sau '@'
# Search: email domain, ten mien email
def extract_email_domains(text: str) -> list[str]:
    # Input  : "Mail a@fpt.com and b@ai.org"
    # Bước 1 : Đặt ngoặc (...) quanh phần sau '@' -> re.findall chỉ trả về phần trong ngoặc
    # Output : ['fpt.com', 'ai.org']
    return re.findall(r"[\w.-]+@([\w.-]+\.[a-zA-Z]+)", text)

# [GỐC - SP26] Trích @username (bỏ '@', không trùng, giữ thứ tự)
# Search: username, @mention
def extract_usernames(text: str) -> list[str]:
    # Input  : "Hi @alice, @bob and @alice!"
    # Bước 1 : Nhóm (...) chỉ lấy chữ+số sau '@' -> ['alice', 'bob', 'alice']
    # Bước 2 : dict.fromkeys(...) để khử trùng nhưng giữ nguyên thứ tự
    # Output : ['alice', 'bob']
    return list(dict.fromkeys(re.findall(r"@([A-Za-z0-9]+)", text)))

# [VARIANT] Trích #hashtag (bỏ '#', không trùng, giữ thứ tự)
# Search: hashtag, #tag
def extract_hashtags(text: str) -> list[str]:
    # Input  : "Learning #Python and #NLP2026! Join #Python."
    # Bước 1 : Nhóm (...) chỉ lấy chữ+số sau '#' -> ['Python', 'NLP2026', 'Python']
    # Bước 2 : dict.fromkeys(...) khử trùng giữ thứ tự
    # Output : ['Python', 'NLP2026']
    return list(dict.fromkeys(re.findall(r"#([A-Za-z0-9]+)", text)))

# [GỐC - SP26] Trích $tag chỉ gồm chữ cái (loại $2025)
# Search: forum tag, $tag
def extract_forum_tags(text: str) -> list[str]:
    # Input  : "Discussing $AI and $2025 and $DataScience!"
    # Bước 1 : Khớp '$' + 1 hay nhiều chữ cái, dừng ở \b (nên $2025 bị loại)
    # Output : ['$AI', '$DataScience']
    return re.findall(r"\$[A-Za-z]+\b", text)

# [GỐC - FA25] Lọc từ chỉ gồm chữ + số và có >= 1 chữ số (loại token có ký tự lạ như item#4)
# Search: alphanumeric with digit, chu va so, item#4
def extract_alnum_with_digit(text: str) -> list[str]:
    # Input  : "I bought 2apples and 3bananas but item#4 was missing"
    # Bước 1 : Tách theo .split() trước để giữ nguyên 'item#4' rồi kiểm tra .isalnum() (item#4 -> False)
    # Bước 2 : Kiểm tra có ít nhất 1 chữ số bên trong bằng any(c.isdigit() ...)
    # Output : ['2apples', '3bananas']
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]

# [VARIANT] Trích xuất biểu thức số học (5*6+9, 12-3), bỏ số đứng lẻ
# Search: bieu thuc so hoc, arithmetic expressions, math
def extract_arithmetic_expressions(text: str) -> list[str]:
    # Input  : "Compute 5*6+9 and 12-3, ignore 42."
    # Bước 1 : \b\d+ khớp số đầu; (?:[+\-*/]\d+)+ bắt >= 1 cụm "toán_tử + số" (non-capturing)
    # Output : ['5*6+9', '12-3']
    return re.findall(r"\b\d+(?:[+\-*/]\d+)+\b", text)

# [GỐC - SP26] Trích xuất Job Title (Title Case từ 2 từ trở lên)
# Search: job title, chuc danh, 2 tu viet hoa
def extract_job_titles(text: str) -> list[str]:
    # Input  : "Hiring Data Scientist and Junior Developer!"
    # Bước 1 : [A-Z][a-z]+ bắt từ Title Case đầu; (?:\s+[A-Z][a-z]+)+ bắt thêm >= 1 từ Title Case nữa
    # Output : ['Data Scientist', 'Junior Developer']
    return re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)

# [GỐC - SP26] Trích từ Title Case 1 từ (Apple, System; loại AI viết hoa toàn bộ)
# Search: capitalized words, title case 1 tu, loai AI
def extract_capitalized_words(text: str) -> list[str]:
    # Input  : "Apple announces new AI System in California."
    # Bước 1 : Tách khoảng trắng & bóc dấu câu 2 đầu ('California.' -> 'California')
    res = []
    for raw in text.split():
        w = raw.strip(string.punctuation)
        # Bước 2 : Chỉ gồm chữ cái, chữ đầu hoa và phần sau viết thường (AI -> 'I' != 'i' nên bị loại)
        if w and w.isalpha() and w != w.lower() and w[1:] == w[1:].lower():
            res.append(w)
    # Output : ['Apple', 'System', 'California']
    return res

# [VARIANT] Chỉ lấy từ viết HOA TOÀN BỘ (>= 2 chữ cái, như AI, NLP, FPT)
# Search: viet hoa toan bo, acronyms, all caps
def extract_all_caps_acronyms(text: str) -> list[str]:
    # Input  : "I study NLP and AI at FPT."
    # Bước 1 : \b[A-Z]{2,}\b khớp các từ có từ 2 chữ cái in hoa trở lên
    # Output : ['NLP', 'AI', 'FPT']
    return re.findall(r"\b[A-Z]{2,}\b", text)

# [VARIANT] Tách chuỗi camelCase / PascalCase thành từng từ
# Search: camelCase, PascalCase, tach chuoi viet lien
def split_camel_case(text: str) -> list[str]:
    # Input  : "trainNLPModel2Fast"
    # Bước 1 : Tách cụm chữ viết tắt [A-Z]+ đứng trước Từ mới, từ thường/Title, hoặc cụm số
    # Output : ['train', 'NLP', 'Model', '2', 'Fast']
    return re.findall(r"[A-Z]+(?=[A-Z][a-z]|\d|\b)|[A-Z]?[a-z]+|\d+", text)

# [REGEX THỰC CHIẾN] Trích xuất URL http/https (tự bóc dấu câu dính cuối)
# Search: url, link, http, https
def extract_urls(text: str) -> list[str]:
    # Input  : "Docs at https://fpt.edu.vn/nlp, see (https://fpt.edu.vn/nlp)."
    # Bước 1 : Bắt chuỗi bắt đầu bằng http:// hoặc https:// đến trước khoảng trắng/ngoặc kép
    raw = re.findall(r"https?://[^\s<>\"']+", text)
    # Bước 2 : Bóc dấu câu ở cuối link (dấu phẩy, chấm, ngoặc đóng) & khử trùng giữ thứ tự
    # Output : ['https://fpt.edu.vn/nlp']
    return list(dict.fromkeys(u.rstrip(".,!?;:)]}") for u in raw if u.rstrip(".,!?;:)]}")))

# [REGEX THỰC CHIẾN] Trích xuất ngày hợp lệ dd/mm/yyyy hoặc dd-mm-yyyy (đồng nhất dấu nối)
# Search: date, ngay thang, dd/mm/yyyy
def extract_dates(text: str) -> list[str]:
    # Input  : "Exam on 04/12/2026, backup 15-01-2027, invalid 32/13/2026 and 05/06-2026."
    # Bước 1 : Ngày 01-31, Tháng 01-12, \1 bắt buộc dấu ngăn cách thứ 2 phải GIỐNG dấu thứ nhất (/ hoặc -)
    pat = re.compile(r"\b(?:0[1-9]|[12]\d|3[01])([/-])(?:0[1-9]|1[0-2])\1\d{4}\b")
    # Bước 2 : Dùng m.group(0) lấy toàn chuỗi khớp (không chỉ lấy nhóm dấu '/') & khử trùng
    # Output : ['04/12/2026', '15-01-2027']
    return list(dict.fromkeys(m.group(0) for m in pat.finditer(text)))

# [REGEX THỰC CHIẾN] Trích xuất số điện thoại VN 10 số bắt đầu bằng 0 & chuẩn hóa liền mạch
# Search: phone, so dien thoai, sdt
def extract_phone_numbers(text: str) -> list[str]:
    # Input  : "Call 0912-345-678 or 0987654321, skip 1234567890."
    # Bước 1 : (?<!\d)0(?:[ -]?\d){9}(?!\d) bắt đúng 10 chữ số bắt đầu bằng 0 (cho phép - hoặc space ở giữa)
    raw = re.findall(r"(?<!\d)0(?:[ -]?\d){9}(?!\d)", text)
    # Bước 2 : Xóa dấu '-' và dấu cách để chuẩn hóa về 10 số liền nhau, bỏ trùng
    # Output : ['0912345678', '0987654321']
    return list(dict.fromkeys(re.sub(r"[ -]", "", p) for p in raw))
```

---

### Nhóm 4: Lọc Từ, Stopwords, Truy Vấn Câu & Rút Gọn

```python
import re
from collections import Counter

# [GỐC - SP26 C Q2 / nlp301c_mẫu Q2] Lọc từ tích cực trong pos_list (không trùng, giữ thứ tự)
# Search: positive words, tu tich cuc, review
def extract_positive_words(review: str, pos_list: list[str] | None = None) -> list[str]:
    # Input  : review = "The movie was amazing and the acting was excellent. Amazing story!"
    # Bước 1 : Tạo set từ tích cực lowercase để tra cứu O(1)
    pos_set = {w.lower() for w in (pos_list or ["good", "great", "excellent", "amazing", "fantastic"])}
    # Bước 2 : Tách từ chữ cái lowercase -> ['the', 'movie', 'was', 'amazing', ..., 'excellent', 'amazing', 'story']
    words = re.findall(r"\b[a-zA-Z]+\b", review.lower())
    # Bước 3 : Lọc từ thuộc pos_set & khử trùng giữ nguyên thứ tự
    # Output : ['amazing', 'excellent']
    return list(dict.fromkeys(w for w in words if w in pos_set))

# [GỐC - FA25 Q2] Lọc từ thuần chữ cái dài > min_len (không trùng, giữ thứ tự)
# Search: long words, tu dai hon 5, min_len
def extract_long_words(text: str, min_len: int = 5) -> list[str]:
    # Input  : text = "Machine learning is fun, and machine learning improves skills!", min_len = 5
    # Bước 1 : Hạ chữ thường, tách từ & bóc dấu câu 2 đầu -> ['machine', 'learning', 'is', 'fun', ...]
    tokens = [w.strip(".,!?;:\"'()") for w in text.lower().split()]
    # Bước 2 : Giữ từ thuần chữ cái dài > min_len và khử trùng giữ thứ tự
    # Output : ['machine', 'learning', 'improves', 'skills']
    return list(dict.fromkeys(w for w in tokens if w.isalpha() and len(w) > min_len))

# [GỐC - SP26] Loại stopwords cố định khỏi câu
# Search: stopwords, extract_keywords, loai tu dung
def extract_keywords(sentence: str, stopwords: list[str]) -> list[str]:
    # Input  : sentence = "AI is transforming the world!", stopwords = ['the', 'is', 'and']
    # Bước 1 : Đưa stopwords vào set lowercase để tra nhanh
    stop_set = {s.lower() for s in stopwords}
    # Bước 2 : Hạ chữ thường, xóa [.,!?] -> "ai is transforming the world"
    cleaned = re.sub(r"[.,!?]", "", sentence.lower())
    # Bước 3 : Tách từ và loại bỏ từ thuộc stop_set
    # Output : ['ai', 'transforming', 'world']
    return [w for w in cleaned.split() if w not in stop_set]

# [VARIANT] Tách đoạn văn thành các cụm dựa trên stop words làm dấu phân cách
# Search: split by stopwords, tach theo tu dung
def split_by_stop_words(text: str, stop_words: list[str]) -> list[str]:
    # Input  : text = "AI and machine learning in healthcare", stop_words = ["and", "in"]
    # Bước 1 : Tạo pattern r"\b(?:and|in)\b" để tách đoạn (ignore case)
    pattern = r"\b(?:" + "|".join(re.escape(w) for w in stop_words) + r")\b"
    parts = re.split(pattern, text, flags=re.IGNORECASE)
    # Bước 2 : Bóc dấu câu/khoảng trắng ở 2 đầu từng cụm và bỏ cụm rỗng
    # Output : ['AI', 'machine learning', 'healthcare']
    return [p.strip(" .,!?:;") for p in parts if p.strip(" .,!?:;")]

# [GỐC - SP24] Giao tập từ vựng (từ xuất hiện ở CẢ text và vocab, sort A-Z)
# Search: common words, giao tu vung, vocab intersection
def common_words(text: str | list[str], vocab: str | list[str]) -> list[str]:
    # Input  : text = "a text and a vocabulary", vocab = "a vocabulary"
    # Bước 1 : Quy đổi cả 2 đầu vào về set từ
    w1 = set(text.split() if isinstance(text, str) else text)
    w2 = set(vocab.split() if isinstance(vocab, str) else vocab)
    # Bước 2 : Lấy phần giao (w1 & w2) rồi sort A-Z
    # Output : ['a', 'vocabulary']
    return sorted(w1 & w2)

# [VARIANT] Hiệu tập từ vựng (những từ CÓ trong text nhưng KHÔNG có trong vocab — OOV)
# Search: words not in vocab, oov, hieu tu vung
def words_not_in_vocab(text: str, vocab: list[str] | set[str]) -> list[str]:
    # Input  : text = "I love Python and Rust", vocab = ["i", "love", "python"]
    # Bước 1 : Lấy tập từ lowercase trong text trừ đi tập vocab lowercase (w1 - w2)
    w1 = set(re.findall(r"\b\w+\b", text.lower()))
    w2 = {v.lower() for v in vocab}
    # Output : ['and', 'rust']
    return sorted(w1 - w2)

# [GỐC - SU26] Tách câu giữ dấu . ! ? và lọc các câu chứa trọn vẹn từ khóa query
# Search: search sentences, loc cau chua tu khoa
def search_sentences(paragraph: str, query: str) -> list[str]:
    # Input  : paragraph = "Python is popular. NLP uses Python! Is Java useful?", query = "python"
    # Bước 1 : Tách từng câu vẫn giữ dấu kết câu -> ['Python is popular.', 'NLP uses Python!', 'Is Java useful?']
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    # Bước 2 : Dùng \b + re.escape(query) + \b khớp nguyên từ (ignore case)
    pattern = re.compile(rf"\b{re.escape(query)}\b", re.IGNORECASE)
    # Output : ['Python is popular.', 'NLP uses Python!']
    return [s for s in sentences if pattern.search(s)]

# [VARIANT] Lọc các câu chứa TẤT CẢ các từ khóa trong queries (bất kỳ -> đổi `all` thành `any`)
# Search: search sentences multi, nhieu tu khoa
def search_sentences_multi(paragraph: str, queries: list[str]) -> list[str]:
    # Input  : paragraph = "Python NLP is fun. Python is fast.", queries = ["python", "nlp"]
    # Bước 1 : Tách câu và biên dịch sẵn danh sách regex cho từng query
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    patterns = [re.compile(rf"\b{re.escape(q)}\b", re.IGNORECASE) for q in queries]
    # Bước 2 : Chỉ giữ câu thỏa all(...) tức chứa đủ mọi từ khóa
    # Output : ['Python NLP is fun.']
    return [s for s in sentences if all(p.search(s) for p in patterns)]

# [GỐC - SU26] Lọc từ theo Prefix (không phân biệt hoa/thường, khử trùng, sort A-Z)
# Search: match prefix, loc tien to, startswith
def match_prefix(words: list[str], prefix: str) -> list[str]:
    # Input  : words = ['apple', 'Application', 'apply', 'banana', 'apple'], prefix = "app"
    # Bước 1 : Lọc từ bắt đầu bằng prefix (lowercase) & khử trùng -> ['apple', 'Application', 'apply']
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    # Bước 2 : Sort theo key=str.lower để không bị chữ hoa nhảy lên trước chữ thường
    # Output : ['apple', 'Application', 'apply']
    return sorted(matched, key=str.lower)

# [GỐC - SP26] Tìm từ DÀI NHẤT trong mỗi câu (hòa -> lấy từ đầu; ngắn nhất -> đổi max thành min)
# Search: longest word per sentence, tu dai nhat moi cau
def longest_word_per_sentence(text: str) -> list[str]:
    # Input  : "AI is transforming industries. NLP is very powerful!"
    # Bước 1 : Tách đoạn thành các câu -> ['AI is transforming industries', 'NLP is very powerful']
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    # Bước 2 : Tách từ trong từng câu rồi lấy max(words, key=len)
    # Output : ['transforming', 'powerful']
    return [max(words, key=len) for s in sentences if (words := re.findall(r"\b[A-Za-z0-9]+\b", s))]

# [VARIANT] Rút gọn văn bản bằng cách xóa bỏ n từ xuất hiện nhiều nhất
# Search: shorten text, rut gon van ban, bo top n tu
def shorten_text(text: str, n: int) -> str:
    # Input  : text = "The cat and the dog chased the bird", n = 1
    # Bước 1 : Tách các từ gốc & đếm tần suất dạng lowercase -> {'the': 3, 'cat': 1, ...}
    words = re.findall(r"\b\w+\b", text)
    if not words or n <= 0:
        return " ".join(words)
    # Bước 2 : Lấy tập n từ phổ biến nhất -> {'the'} rồi lọc bỏ chúng, giữ nguyên chữ gốc các từ còn lại
    banned = {w for w, _ in Counter(w.lower() for w in words).most_common(n)}
    # Output : "cat and dog chased bird"
    return " ".join(w for w in words if w.lower() not in banned)
```

---

### Nhóm 5: Kiểm Tra Logic (`True` / `False`), Sắp Xếp & Mảng 2D

#### 5.1 Kiểm tra điều kiện Logic (`True` / `False`)
```python
import re
from collections import Counter

# [GỐC - SP26] Phát hiện Spam (có ít nhất 1 từ lặp > threshold lần)
# Search: spam, is_spam, tu lap qua 3 lan
def is_spam(tweet: str, threshold: int = 3) -> bool:
    # Input  : tweet = "Buy now buy now buy now buy now amazing deal", threshold = 3
    # Bước 1 : Tách từ lowercase & đếm -> {'buy': 4, 'now': 4, 'amazing': 1, 'deal': 1}
    counts = Counter(re.findall(r"\b\w+\b", tweet.lower()))
    # Bước 2 : Kiểm tra có bất kỳ tần suất nào > 3 không (4 > 3 -> True)
    # Output : True
    return any(c > threshold for c in counts.values())

# [GỐC - SP26] Kiểm tra 2 câu có phân bố tần suất từ giống hệt nhau không
# Search: same word usage, chatbot identical, so sanh tan suat 2 cau
def are_identical_word_usage(s1: str, s2: str) -> bool:
    # Input  : s1 = "AI will change the world", s2 = "the world will change AI"
    # Bước 1 : Tách từ lowercase mỗi câu và so sánh 2 Counter với nhau
    w1 = re.findall(r"\b\w+\b", s1.lower())
    w2 = re.findall(r"\b\w+\b", s2.lower())
    # Output : True
    return Counter(w1) == Counter(w2)

# [GỐC - SP26] Phát hiện câu hỏi (kết thúc bằng '?') bị lặp lại (không phân biệt hoa/thường)
# Search: repeated questions, cau hoi lap lai
def has_repeated_questions(text: str) -> bool:
    # Input  : "Where is the library? What time does it open? Where is the library?"
    # Bước 1 : Bắt các câu kết thúc bằng '?', chuẩn hóa khoảng trắng và hạ chữ thường
    questions = [re.sub(r"\s+", " ", q.strip().lower()) for q in re.findall(r"[^.?!]+\?", text)]
    # Bước 2 : Nếu số câu hỏi != số câu hỏi duy nhất trong set -> có lặp lại
    # Output : True
    return len(questions) != len(set(questions))

# [GỐC - FA25] Kiểm tra Isogram (không có chữ cái nào lặp lại, bỏ qua hoa/thường & ký tự khác)
# Search: isogram, khong lap chu cai
def is_isogram(sentence: str) -> bool:
    # Input  : "lamp" -> True | "learning" -> False (chữ 'n' lặp 2 lần)
    # Bước 1 : Lọc chỉ lấy các chữ cái và hạ về chữ thường -> ['l', 'a', 'm', 'p']
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    # Bước 2 : So sánh độ dài list với độ dài set
    # Output : True (với "lamp")
    return len(letters) == len(set(letters))

# [VARIANT] Kiểm tra Pangram (chứa đủ tất cả 26 chữ cái tiếng Anh a-z)
# Search: pangram, du 26 chu cai
def is_pangram(sentence: str) -> bool:
    # Input  : "The quick brown fox jumps over the lazy dog"
    # Bước 1 : Đưa tất cả chữ cái ASCII lowercase vào set để đếm số chữ cái phân biệt
    letters = {ch.lower() for ch in sentence if ch.isascii() and ch.isalpha()}
    # Output : True (đủ 26 chữ cái)
    return len(letters) == 26

# [VARIANT] Kiểm tra Palindrome (chuỗi đối xứng xuôi ngược, bỏ dấu câu & khoảng trắng)
# Search: palindrome, doi xung
def is_palindrome(sentence: str) -> bool:
    # Input  : "A man, a plan, a canal: Panama"
    # Bước 1 : Giữ ký tự chữ-số lowercase -> ['a','m','a','n','a','p','l','a','n','a','c','a','n','a','l','p','a','n','a','m','a']
    chars = [ch.lower() for ch in sentence if ch.isalnum()]
    # Bước 2 : So sánh list với list đảo ngược chars[::-1]
    # Output : True
    return chars == chars[::-1]

# [VARIANT] Kiểm tra Anagram (2 chuỗi tạo từ cùng tập chữ cái & số lần như nhau)
# Search: anagram, dao chu
def is_anagram(s1: str, s2: str) -> bool:
    # Input  : s1 = "Listen", s2 = "Silent"
    # Bước 1 : Đếm tần suất từng chữ cái lowercase của mỗi chuỗi
    c1 = Counter(ch.lower() for ch in s1 if ch.isalpha())
    c2 = Counter(ch.lower() for ch in s2 if ch.isalpha())
    # Output : True
    return c1 == c2

# [VARIANT] Kiểm tra Tautogram (mọi từ chữ cái đều bắt đầu bằng cùng 1 chữ cái)
# Search: tautogram, cung chu cai dau
def is_tautogram(text: str) -> bool:
    # Input  : "Peter Piper picked pickled peppers!"
    # Bước 1 : Tách toàn bộ từ chữ cái lowercase -> ['peter', 'piper', 'picked', 'pickled', 'peppers']
    words = re.findall(r"[a-z]+", text.lower())
    # Bước 2 : Kiểm tra mọi từ có w[0] == words[0][0] ('p')
    # Output : True
    return bool(words) and all(w[0] == words[0][0] for w in words)

# [VARIANT] Kiểm tra dấu ngoặc (), [], {} có mở-đóng cân bằng và đúng thứ tự lồng nhau
# Search: brackets balanced, can bang ngoac, stack
def are_brackets_balanced(text: str) -> bool:
    # Input  : "score = (a[0] + {b * 2})"
    # Bước 1 : Dùng stack đẩy ngoặc mở vào; gặp ngoặc đóng thì pop ra kiểm tra có khớp cặp không
    pairs = {")": "(", "]": "[", "}": "{"}
    openers, stack = set(pairs.values()), []
    for ch in text:
        if ch in openers:
            stack.append(ch)
        elif ch in pairs and (not stack or stack.pop() != pairs[ch]):
            return False
    # Bước 2 : Hợp lệ khi stack rỗng hoàn toàn sau khi duyệt hết chuỗi
    # Output : True
    return not stack
```

#### 5.2 Sắp xếp, Validate định dạng (`IPv4`, `Password`), Mảng 2D & Index
```python
import re

# [VARIANT] Gom nhóm các từ là anagram của nhau (sắp xếp trong nhóm & giữa các nhóm A-Z)
# Search: group anagrams, gom nhom dao chu
def group_anagrams(words: list[str]) -> list[list[str]]:
    # Input  : ['eat', 'Tea', 'tan', 'ate', 'nat', 'bat']
    # Bước 1 : Chuẩn hóa key bằng "".join(sorted(low)) ('eat' -> 'aet') rồi gom vào dict
    groups: dict[str, list[str]] = {}
    for w in words:
        low = w.lower()
        groups.setdefault("".join(sorted(low)), []).append(low)
    # Bước 2 : Sort từng nhóm bên trong rồi sort các nhóm theo phần tử đầu tiên
    # Output : [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
    return sorted((sorted(g) for g in groups.values()), key=lambda g: g[0])

# [VARIANT] Sắp xếp danh sách họ tên đầy đủ theo TÊN (từ cuối cùng), trùng thì xét cả họ tên
# Search: sort full names, sap xep theo ten
def sort_full_names_by_lastname(names: list[str]) -> list[str]:
    # Input  : ['Nguyen Van An', 'Tran Minh Binh', 'Le Thi An']
    # Bước 1 : Dùng tuple key (full.split()[-1].lower(), full.lower())
    # Output : ['Le Thi An', 'Nguyen Van An', 'Tran Minh Binh']
    return sorted(names, key=lambda full: (full.split()[-1].lower(), full.lower()))

# [GỐC - SU26] Kiểm tra địa chỉ IPv4 hợp lệ (4 phần nguyên 0..255; tùy chọn cấm số 0 đầu)
# Search: ipv4, is_valid_ipv4, dia chi ip
def is_valid_ipv4(text: str, forbid_leading_zero: bool = False) -> bool:
    # Input  : "192.168.1.25" -> True | "192.168.1.-5" -> False | "192.168.01.1" (forbid=True) -> False
    # Bước 1 : Tách bằng dấu '.' và kiểm tra phải có đúng 4 phần
    parts = text.strip().split(".")
    if len(parts) != 4:
        return False
    # Bước 2 : Mỗi phần phải là chữ số ASCII (chặn '-5', số Unicode '²') và nằm trong 0..255
    for p in parts:
        if not (p.isascii() and p.isdigit()) or not (0 <= int(p) <= 255):
            return False
        if forbid_leading_zero and len(p) > 1 and p[0] == "0":
            return False
    # Output : True (nếu mọi phần đều hợp lệ)
    return True

# [VARIANT] Kiểm tra Strong Password (len >= 8, không space, hoa, thường, >= 3 số, ký tự đặc biệt)
# Search: password, mat khau manh
def is_valid_strong_password(password: str) -> bool:
    # Input  : "NlpExam2026!"
    # Bước 1 : Loại ngay nếu rỗng, dài < 8, hoặc chứa khoảng trắng
    if not password or len(password) < 8 or any(ch.isspace() for ch in password):
        return False
    # Bước 2 : Kiểm tra đủ 4 điều kiện: có hoa, có thường, >= 3 chữ số, có ký tự đặc biệt
    # Output : True
    return (
        any(ch.isupper() for ch in password)
        and any(ch.islower() for ch in password)
        and sum(ch.isdigit() for ch in password) >= 3
        and any(not ch.isalnum() for ch in password)
    )

# [GỐC - SP24] Tạo mảng 2 chiều word_vowels[length][vowels] chứa set các từ
# Search: word_vowels, mang 2 chieu set, nguyen am
def build_word_vowels(words: list[str]) -> list[list[set[str]]]:
    # Input  : ["cat", "dog", "code"]
    if not words:
        return []
    vowels = set("aeiou")
    # Bước 1 : Tính (độ dài l, số nguyên âm v, từ w) và tìm max_l, max_v
    items = [(len(w), sum(ch in vowels for ch in w.lower()), w) for w in words]
    max_l, max_v = max(l for l, _, _ in items), max(v for _, v, _ in items)
    # Bước 2 : Cấp phát lưới bằng list comprehension (CẤM dùng * vì sẽ dính chung 1 set!)
    table = [[set() for _ in range(max_v + 1)] for _ in range(max_l + 1)]
    for l, v, w in items:
        table[l][v].add(w)
    # Output : table[3][1] == {'cat', 'dog'}, table[4][2] == {'code'}
    return table

# [VARIANT] Tạo mảng 2 chiều word_nonvowels[length][non_vowels] chứa set các từ theo số phụ âm
# Search: word_nonvowels, phu am, mang 2 chieu
def build_word_nonvowels(text: str) -> list[list[set[str]]]:
    # Input  : "cat code AI"
    words = re.findall(r"\b[a-zA-Z]+\b", text)
    if not words:
        return []
    vowels = set("aeiou")
    # Bước 1 : Cấp phát lưới (max_l + 1) x (max_l + 1)
    max_l = max(len(w) for w in words)
    table: list[list[set[str]]] = [[set() for _ in range(max_l + 1)] for _ in range(max_l + 1)]
    # Bước 2 : Đếm số chữ cái không phải nguyên âm và thêm vào table[l][n]
    for w in words:
        n = sum(1 for ch in w.lower() if ch not in vowels)
        table[len(w)][n].add(w)
    # Output : table[3][2] == {'cat'}, table[4][2] == {'code'}, table[2][0] == {'AI'}
    return table

# [VARIANT] Xây dựng Inverted Index (ánh xạ từ -> danh sách doc_id xuất hiện tăng dần)
# Search: inverted index, chi muc nguoc
def build_inverted_index(docs: list[str]) -> dict[str, list[int]]:
    # Input  : ["Python NLP", "NLP data!", "Python data Python"]
    index: dict[str, set[int]] = {}
    # Bước 1 : Duyệt từng doc_id và thêm doc_id vào set của từng từ
    for doc_id, doc in enumerate(docs):
        for w in re.sub(r"[.,!?]", " ", doc.lower()).split():
            index.setdefault(w, set()).add(doc_id)
    # Bước 2 : Chuyển set -> list sorted và sort key từ A-Z
    # Output : {'data': [1, 2], 'nlp': [0, 1], 'python': [0, 2]}
    return {w: sorted(ids) for w, ids in sorted(index.items())}
```

---

### Nhóm 6: Quy Đổi Các Dạng NLTK / spaCy Sang 100% Pure Stdlib

```python
import re
from collections import Counter

# [Thay NLTK WordPunctTokenizer] Tách từ và toàn bộ dấu câu thành token riêng
# Search: split_punctuation, wordpunct, tach dau cau
def split_punctuation(text: str) -> list[str]:
    # Input  : "Reset your password if you just can't remember your old one."
    # Bước 1 : \w+ bắt khối chữ/số; [^\w\s]+ bắt khối dấu câu đứng riêng (kể cả dấu ')
    # Output : ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']
    return re.findall(r"\w+|[^\w\s]+", text)

# [Thay NLTK FreqDist] Lọc từ chữ cái dài < max_len và sắp xếp giảm dần theo tần suất
# Search: freqdist, short words, tu ngan nhat
def short_words_freqdist(text: str, max_len: int = 4) -> list[str]:
    # Input  : text = "a a a is is on hello world", max_len = 4
    # Bước 1 : Tách từ chữ cái -> lọc từ len < 4 -> ['a', 'a', 'a', 'is', 'is', 'on']
    short_words = [w for w in re.findall(r"\b[a-zA-Z]+\b", text) if len(w) < max_len]
    # Bước 2 : Counter(short_words).most_common() sắp giảm dần theo số lần xuất hiện
    # Output : ['a', 'is', 'on']
    return [w for w, _ in Counter(short_words).most_common()]

# [Thay spaCy PRON/PRP] Trích xuất đại từ nhân xưng (loại đại từ sở hữu his, my, your...)
# Search: pronouns, dai tu nhan xung, spacy pron
def extract_pronouns(text: str) -> list[str]:
    # Input  : "John is happy. He told his mom. She was elated"
    # Bước 1 : Chỉ bắt các đại từ nhân xưng chuẩn (không chứa 'his', 'my', 'your', 'their')
    # Output : ['He', 'She']
    return re.findall(r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b", text, flags=re.IGNORECASE)
```

---

## 3. Công Thức NLP Dự Phòng (100% Stdlib — `math` & `Counter`)

> Dùng khi đề thi ra các bài **đo lường / xác suất / vector / đánh giá** theo giáo trình NLP301c Coursera mà **không được import `nltk`, `sklearn`, `numpy`**.

### 3.1 Tỷ lệ phần trăm, Lexical Diversity, Dice & Cosine Similarity
```python
import math
import re
from collections import Counter

# [Đề SU23 Q1] Phần trăm (%) xuất hiện của một từ trong văn bản (hỗ trợ str hoặc list[str])
# Search: percent, phan tram tu
def percent(word: str, text: str | list[str]) -> float:
    # Input  : word = "the", text = "the cat and the dog"
    # Bước 1 : Tách từ lowercase -> ['the', 'cat', 'and', 'the', 'dog'] (total = 5, count('the') = 2)
    tokens = re.findall(r"\b\w+\b", text.lower()) if isinstance(text, str) else [str(w).lower() for w in text]
    # Bước 2 : Tính (count / total) * 100, làm tròn 2 chữ số thập phân
    # Output : 40.0
    return round(100.0 * tokens.count(word.lower()) / len(tokens), 2) if tokens else 0.0

# [Coursera Chương 1] Type-Token Ratio (|V| / N): độ đa dạng từ vựng
# Search: lexical diversity, ttr, da dang tu vung
def lexical_diversity(text: str) -> float:
    # Input  : "Code fast, test fast, learn fast!"
    # Bước 1 : Tách từ lowercase bỏ [.,!?] -> 6 từ, trong đó tập set có 4 từ duy nhất
    words = re.sub(r"[.,!?]", " ", text.lower()).split()
    # Bước 2 : Tính 4 / 6 làm tròn 4 chữ số thập phân
    # Output : 0.6667
    return round(len(set(words)) / len(words), 4) if words else 0.0

# [Biến thể Jaccard] Dice Similarity: 2 * |A & B| / (|A| + |B|)
# Search: dice similarity, sorensen dice
def dice_similarity(s1: str, s2: str) -> float:
    # Input  : s1 = "I love NLP", s2 = "I love AI"
    # Bước 1 : Tạo 2 tập từ (mỗi tập 3 phần tử, giao có 2 phần tử)
    set1 = set(re.findall(r"\b[a-z0-9]+\b", s1.lower()))
    set2 = set(re.findall(r"\b[a-z0-9]+\b", s2.lower()))
    # Bước 2 : Tính 2 * 2 / (3 + 3) = 4 / 6 = 0.67
    denom = len(set1) + len(set2)
    # Output : 0.67
    return round(2 * len(set1 & set2) / denom, 2) if denom else 0.0

# [Thay sklearn Cosine] Cosine Similarity giữa 2 vector tần suất từ bằng math.sqrt
# Search: cosine similarity, tich vo huong
def cosine_similarity(sent1: str, sent2: str) -> float:
    # Input  : sent1 = "I love Python and NLP", sent2 = "I love Python!"
    # Bước 1 : Đếm tần suất từng từ của 2 câu -> c1 (5 từ), c2 (3 từ)
    c1 = Counter(re.sub(r"[.,!?]", " ", sent1.lower()).split())
    c2 = Counter(re.sub(r"[.,!?]", " ", sent2.lower()).split())
    # Bước 2 : Tích vô hướng các từ chung ('i', 'love', 'python' -> dot = 3) & độ dài L2
    dot = sum(c1[w] * c2[w] for w in c1.keys() & c2.keys())
    norm1 = math.sqrt(sum(v * v for v in c1.values()))
    norm2 = math.sqrt(sum(v * v for v in c2.values()))
    # Output : 0.7746
    return round(dot / (norm1 * norm2), 4) if norm1 and norm2 else 0.0
```

### 3.2 TF-IDF, Laplace Smoothing, Perplexity & Bag-of-Words
```python
import math
import re
from collections import Counter

# [TF-IDF] Tìm từ đặc trưng có TF * log(N / df) cao nhất trong mỗi tài liệu (hòa -> A-Z)
# Search: tfidf, tf-idf, idf
def top_tfidf_word_per_doc(docs: list[str]) -> list[str]:
    # Input  : ["python code python", "java server code", "nlp model code"]
    if not docs:
        return []
    # Bước 1 : Tokenize từng tài liệu & tính Document Frequency `df` (số tài liệu chứa từ w)
    tokenized = [re.sub(r"[.,!?]", " ", d.lower()).split() for d in docs]
    n_docs = len(tokenized)
    df: Counter[str] = Counter()
    for words in tokenized:
        df.update(set(words))
    # Bước 2 : Trong mỗi doc tính score = (count / len(words)) * math.log(N / df[w]) và chọn từ điểm cao nhất
    res = []
    for words in tokenized:
        if not words:
            res.append("")
            continue
        tf = Counter(words)
        scored = {w: (c / len(words)) * math.log(n_docs / df[w]) for w, c in tf.items()}
        best_w, _ = min(scored.items(), key=lambda kv: (-kv[1], kv[0]))
        res.append(best_w)
    # Output : ['python', 'java', 'model']
    return res

# [Laplace Smoothing] Tính xác suất làm trơn P(w) = (C(w) + k) / (N + k * |V|)
# Search: laplace, add-k smoothing, xac suat tu
def laplace_smoothed_prob(word: str, text: str, k: float = 1.0) -> float:
    # Input  : word = "ai", text = "Data science uses data and code.", k = 1.0
    # Bước 1 : Tách từ (N = 6) & đếm từ phân biệt (|V| = 5), C("ai") = 0
    words = re.sub(r"[.,!?]", " ", text.lower()).split()
    counts = Counter(words)
    denom = len(words) + k * len(counts)
    # Bước 2 : (0 + 1) / (6 + 1 * 5) = 1 / 11 = 0.0909
    # Output : 0.0909
    return round((counts[word.lower()] + k) / denom, 4) if denom else 0.0

# [Bigram Language Model] Tính log2 P(test_sent) và Perplexity (Add-k smoothing, đệm <s>, </s>)
# Search: perplexity, bigram prob, language model
def bigram_logprob_and_perplexity(corpus_sents: list[str], test_sent: str, k: float = 1.0) -> dict[str, float]:
    # Input  : corpus_sents = ["i love nlp", "i love python", "i learn nlp"], test_sent = "i love nlp", k = 1.0
    # Bước 1 : Đệm <s>, </s> cho từng câu để đếm unigrams, bigrams và kích thước từ vựng |V|
    unigrams, bigrams, vocab = Counter(), Counter(), {"</s>"}
    for sent in corpus_sents:
        words = ["<s>"] + re.sub(r"[.,!?]", " ", sent.lower()).split() + ["</s>"]
        vocab.update(w for w in words if w != "<s>")
        unigrams.update(words[:-1])
        bigrams.update(zip(words, words[1:]))
    # Bước 2 : Tính tổng log2 xác suất các bigram trong test_sent và suy ra Perplexity = 2^(-log2_prob / M)
    test_tokens = ["<s>"] + re.sub(r"[.,!?]", " ", test_sent.lower()).split() + ["</s>"]
    v_size = len(vocab)
    log2_prob = sum(
        math.log2((bigrams[(p, c)] + k) / (unigrams[p] + k * v_size))
        for p, c in zip(test_tokens, test_tokens[1:])
    )
    m_steps = len(test_tokens) - 1
    ppl = 2 ** (-log2_prob / m_steps) if m_steps > 0 else 0.0
    # Output : {'log2_prob': -6.1699, 'perplexity': 2.913}
    return {"log2_prob": round(log2_prob, 4), "perplexity": round(ppl, 4)}

# [Bag-of-Words] Biểu diễn câu thành vector Binary (0/1) và Count theo thứ tự vocab
# Search: bow, bag of words, vector hoa
def sentence_to_bow_vector(sentence: str, vocab: list[str]) -> dict[str, list[int]]:
    # Input  : sentence = "NLP is great, NLP!", vocab = ['ai', 'great', 'is', 'nlp']
    # Bước 1 : Đếm tần suất từ trong câu -> {'nlp': 2, 'is': 1, 'great': 1}
    counts = Counter(re.sub(r"[.,!?]", " ", sentence.lower()).split())
    # Bước 2 : Ánh xạ theo đúng thứ tự của `vocab`
    # Output : {'binary': [0, 1, 1, 1], 'count': [0, 1, 1, 2]}
    return {
        "binary": [1 if counts[w.lower()] > 0 else 0 for w in vocab],
        "count": [counts[w.lower()] for w in vocab],
    }

# [Encode & Padding] Chuyển câu thành chuỗi ID theo word2idx, đệm <PAD> hoặc cắt về max_len
# Search: encode, padding, word2idx, unk
def encode_and_pad(sentence: str, word2idx: dict[str, int], max_len: int) -> list[int]:
    # Input  : sentence = "NLP rocks!", word2idx = {'<PAD>': 0, '<UNK>': 1, 'nlp': 4}, max_len = 4
    # Bước 1 : Tách từ và ánh xạ tối đa max_len từ đầu ('nlp' -> 4, 'rocks' -> 1 (<UNK>)) -> [4, 1]
    pad_id, unk_id = word2idx.get("<PAD>", 0), word2idx.get("<UNK>", 1)
    words = re.sub(r"[.,!?]", " ", sentence.lower()).split()
    ids = [word2idx.get(w, unk_id) for w in words[:max_len]]
    # Bước 2 : Đệm thêm pad_id (0) ở cuối cho đủ độ dài max_len
    # Output : [4, 1, 0, 0]
    return ids + [pad_id] * (max_len - len(ids))
```

### 3.3 Edit Distance & Các Chỉ Số Đánh Giá (`Accuracy / P / R / F1`, `BLEU-1 / ROUGE-1`)
```python
import re
from collections import Counter

# [Levenshtein DP] Tính khoảng cách chỉnh sửa tối thiểu (mặc định ins=1, del=1, rep=2; chuẩn 1-1-1 truyền rep_cost=1)
# Search: edit distance, levenshtein, khoang cach sua
def min_edit_distance(source: str, target: str, ins_cost: int = 1, del_cost: int = 1, rep_cost: int = 2) -> int:
    # Input  : source = "play", target = "stay", ins_cost = 1, del_cost = 1, rep_cost = 2
    # Bước 1 : Khởi tạo bảng DP (m+1) x (n+1) với hàng 0 và cột 0 là chi phí thêm/xóa
    m, n = len(source), len(target)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        dp[i][0] = i * del_cost
    for j in range(1, n + 1):
        dp[0][j] = j * ins_cost
    # Bước 2 : Điền bảng DP theo 3 phép biến đổi (xóa, chèn, thay thế)
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            sub = 0 if source[i - 1] == target[j - 1] else rep_cost
            dp[i][j] = min(dp[i - 1][j] + del_cost, dp[i][j - 1] + ins_cost, dp[i - 1][j - 1] + sub)
    # Output : 4 (p -> s tốn 2, l -> t tốn 2)
    return dp[m][n]

# [Đánh giá phân loại nhị phân] Tính Accuracy, Precision, Recall, F1 cho lớp 1
# Search: accuracy, precision, recall, f1, confusion matrix
def binary_classification_metrics(y_true: list[int], y_pred: list[int]) -> dict[str, float]:
    # Input  : y_true = [1, 1, 0, 1, 0, 0], y_pred = [1, 0, 0, 1, 1, 0]
    # Bước 1 : Đếm TP=2, TN=2, FP=1, FN=1
    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)
    # Bước 2 : Tính các chỉ số và làm tròn 4 chữ số thập phân
    acc = (tp + tn) / len(y_true) if y_true else 0.0
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    # Output : {'accuracy': 0.6667, 'precision': 0.6667, 'recall': 0.6667, 'f1': 0.6667}
    return {"accuracy": round(acc, 4), "precision": round(prec, 4), "recall": round(rec, 4), "f1": round(f1, 4)}

# [BLEU-1 / ROUGE-1] Tính Precision, Recall, F1 giữa câu ứng viên và câu tham chiếu
# Search: bleu, rouge, unigram overlap
def unigram_bleu_rouge_f1(candidate: str, reference: str) -> dict[str, float]:
    # Input  : candidate = "the the the cat", reference = "the cat sat"
    # Bước 1 : Đếm overlap cắt trần bằng min(c_cand[w], c_ref[w]) -> 'the': 1, 'cat': 1 -> overlap = 2
    cand_w = re.sub(r"[.,!?]", " ", candidate.lower()).split()
    ref_w = re.sub(r"[.,!?]", " ", reference.lower()).split()
    c_cand, c_ref = Counter(cand_w), Counter(ref_w)
    overlap = sum(min(c_cand[w], c_ref[w]) for w in c_cand.keys() & c_ref.keys())
    # Bước 2 : precision = 2 / 4 = 0.5, recall = 2 / 3 = 0.6667, f1 = 0.5714
    prec = overlap / len(cand_w) if cand_w else 0.0
    rec = overlap / len(ref_w) if ref_w else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    # Output : {'precision': 0.5, 'recall': 0.6667, 'f1': 0.5714}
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
