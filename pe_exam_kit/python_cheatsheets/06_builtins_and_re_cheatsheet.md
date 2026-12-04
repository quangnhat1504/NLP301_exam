# 06. Built-ins (`sorted`, `zip`, `any`, `all`...) & `re` Core Cheat Sheet

> Tổng hợp các hàm built-in và hàm của thư viện chuẩn `re` hay kết hợp trực tiếp với `str`, `list`, `tuple`, `set`, `dict`.

---

## 1. Các hàm Built-in Python hay dùng nhất trong NLP301c

```python
# zip(a, b): ghép cặp các phần tử tương ứng (dừng ở iterable ngắn hơn)
# Input : ['a', 'b', 'c'] -> Output zip(words, words[1:]): [('a', 'b'), ('b', 'c')]
words = ["a", "b", "c"]
bigrams = list(zip(words, words[1:]))

# enumerate(iterable, start=0): lấy cả chỉ số và giá trị khi duyệt
# Input : ["doc0", "doc1"] -> Output: [(0, 'doc0'), (1, 'doc1')]
indexed = list(enumerate(["doc0", "doc1"]))

# any(cond) & all(cond): kiểm tra có ít nhất 1 đúng / tất cả đều đúng
# Input : "abc12" -> Output: has_digit = True, all_lower = False
has_digit = any(ch.isdigit() for ch in "abc12")
all_lower = all(ch.islower() for ch in "abc12")

# min / max với key=len: tìm từ ngắn nhất / dài nhất (hòa -> giữ từ ĐẦU TIÊN!)
# Input : ['AI', 'is', 'powerful', 'fast'] -> Output: max='powerful', min='AI'
longest = max(["AI", "is", "powerful", "fast"], key=len)
shortest = min(["AI", "is", "powerful", "fast"], key=len)

# sum(cond): đếm nhanh số phần tử thỏa điều kiện (vì True == 1, False == 0)
# Input : "Hello 2026!" -> số chữ số = 4, số chữ cái = 5
digit_cnt = sum(ch.isdigit() for ch in "Hello 2026!")

# round(x, n): làm tròn n chữ số thập phân (trả float)
# Input : 2 / 3, n = 2 -> Output: 0.67
r = round(2 / 3, 2)

# ord(ch) / chr(code): đổi ký tự <-> mã ASCII (tiện cho Caesar / kiểm tra bảng chữ cái)
# Input : 'A' -> 65 | 65 -> 'A'
code = ord("A")
char = chr(65)
```

---

## 2. 6 Hàm cốt lõi của Module `re` (Regular Expressions)

```python
import re

text = "Room 101 and Room 202!"

# 1. re.findall(pattern, text): trả về LIST tất cả phần khớp (nếu có (...) chỉ trả phần trong ngoặc!)
# Input : "Room 101 and Room 202!", r"\d+" -> Output: ['101', '202']
nums = re.findall(r"\d+", text)

# 2. re.search(pattern, text): tìm khớp ĐẦU TIÊN -> trả về Match object hoặc None
# Input : "Room 101 and Room 202!", r"\d+" -> Output: "101"
m = re.search(r"\d+", text)
first_num = m.group(0) if m else None

# 3. re.match(pattern, text): CHỈ kiểm tra khớp TỪ ĐẦU CHUỖI (vị trí 0)
# Input : "101 Room" -> khớp "101" | "Room 101" -> None!
m_start = re.match(r"\d+", text)  # None

# 4. re.sub(pattern, repl, text): thay thế tất cả phần khớp bằng repl
# Input : "Room 101 and Room 202!", r"\d+", "" -> Output: "Room  and Room !"
no_num = re.sub(r"\d+", "", text)

# 5. re.split(pattern, text): tách chuỗi theo biểu thức regex
# Input : "Hi! How are you? Fine.", r"[.!?]+" -> Output: ['Hi', ' How are you', ' Fine', '']
parts = [p.strip() for p in re.split(r"[.!?]+", "Hi! How are you? Fine.") if p.strip()]

# 6. re.escape(query) + re.compile(..., re.IGNORECASE): tìm nguyên từ động khi query có ký tự đặc biệt như "C++"
# Input : text = "Use C++ today.", query = "C++" -> Output: True
pat = re.compile(rf"(?<!\w){re.escape('C++')}(?!\w)", re.IGNORECASE)
found_cpp = bool(pat.search("Use C++ today."))
```
