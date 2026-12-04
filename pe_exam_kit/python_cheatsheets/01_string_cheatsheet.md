# 01. String (`str`) & Module `string` Cheat Sheet

> Lưu ý: Trong Python, `str` là **immutable** (bất biến) — mọi method đều trả về **chuỗi mới**, không sửa chuỗi gốc tại chỗ.

---

## 1. Chuyển đổi hoa / thường (Case Conversion)

```python
s = "hELLO wORLD 123"

# .lower(): chuyển toàn bộ về chữ thường
# Input : "hELLO wORLD 123"
# Output: "hello world 123"
r1 = s.lower()

# .upper(): chuyển toàn bộ về chữ hoa
# Input : "hELLO wORLD 123"
# Output: "HELLO WORLD 123"
r2 = s.upper()

# .capitalize(): viết hoa CHỮ CÁI ĐẦU TIÊN của cả chuỗi, các ký tự sau về chữ thường
# Input : "hELLO wORLD"
# Output: "Hello world"
r3 = "hELLO wORLD".capitalize()

# .title(): viết hoa chữ cái đầu của MỖI TỪ
# Input : "natural language processing"
# Output: "Natural Language Processing"
r4 = "natural language processing".title()

# .swapcase(): đảo ngược hoa <-> thường
# Input : "AbC"
# Output: "aBc"
r5 = "AbC".swapcase()

# .casefold(): hạ chữ thường mạnh hơn .lower() (hỗ trợ ký tự Unicode đặc biệt)
# Input : "Straße"
# Output: "strasse"
r6 = "Straße".casefold()
```

---

## 2. Cắt khoảng trắng, tách chuỗi & nối chuỗi (`strip`, `split`, `join`)

```python
# .strip() / .lstrip() / .rstrip(): cắt ký tự ở 2 đầu / bên trái / bên phải (mặc định là khoảng trắng)
# Input : "  hello  "
# Output: "hello" | "hello  " | "  hello"
a1 = "  hello  ".strip()
a2 = "  hello  ".lstrip()
a3 = "  hello  ".rstrip()

# .strip(chars): cắt TẤT CẢ các ký tự thuộc tập chars ở 2 đầu (không cắt ở giữa!)
# Input : ".,!hello-world!?"
# Output: "hello-world"
a4 = ".,!hello-world!?".strip(".,!?")

# .removeprefix(p) / .removesuffix(s) (Python 3.9+): xóa đúng 1 tiền tố / hậu tố nếu có (an toàn hơn .strip()!)
# Input : "unhappy" -> Output: "happy" | "test.py" -> Output: "test"
a5 = "unhappy".removeprefix("un")
a6 = "test.py".removesuffix(".py")

# .split(): tách theo mọi khoảng trắng liên tiếp, TỰ BỎ khoảng trắng đầu/cuối (khuyên dùng!)
# Input : "  a   b  c  "
# Output: ['a', 'b', 'c']
b1 = "  a   b  c  ".split()

# .split(" "): tách đúng theo ĐÚNG 1 dấu cách -> dễ sinh chuỗi rỗng "" nếu có nhiều dấu cách!
# Input : "a  b"
# Output: ['a', '', 'b']
b2 = "a  b".split(" ")

# .split(sep, maxsplit): giới hạn số lần tách từ trái sang; .rsplit(sep, maxsplit): tách từ phải sang
# Input : "user:pass:extra" -> Output: ['user', 'pass:extra']
b3 = "user:pass:extra".split(":", 1)
# Input : "a/b/c.py" -> Output: ['a/b', 'c.py']
b4 = "a/b/c.py".rsplit("/", 1)

# .splitlines(): tách theo các ký tự xuống dòng (\n, \r\n)
# Input : "line1\nline2\r\nline3"
# Output: ['line1', 'line2', 'line3']
b5 = "line1\nline2\r\nline3".splitlines()

# sep.join(iterable): nối các chuỗi trong list/tuple bằng sep (mọi phần tử phải là str!)
# Input : ['nlp', 'is', 'fun']
# Output: "nlp-is-fun"
c1 = "-".join(["nlp", "is", "fun"])
```

---

## 3. Tìm kiếm & Thay thế (`find`, `index`, `count`, `replace`)

```python
text = "apple banana apple"

# .find(sub): trả về chỉ số (index) đầu tiên tìm thấy, KHÔNG thấy trả về -1
# Input : "apple banana apple", sub="banana" -> Output: 6 | sub="cat" -> Output: -1
idx1 = text.find("banana")
idx2 = text.find("cat")

# .rfind(sub): tìm từ phải sang trái (vị trí xuất hiện cuối cùng)
# Input : "apple banana apple", sub="apple" -> Output: 13
idx3 = text.rfind("apple")

# .index(sub): giống .find() nhưng KHÔNG thấy sẽ văng lỗi ValueError (cẩn thận khi dùng!)
# Input : "apple banana apple", sub="apple" -> Output: 0
idx4 = text.index("apple")

# .count(sub): đếm số lần xuất hiện KHÔNG CHỒNG LẤP của chuỗi con
# Input : "apple banana apple", sub="apple" -> Output: 2
cnt = text.count("apple")

# .replace(old, new[, count]): thay thế toàn bộ (hoặc tối đa count lần)
# Input : "apple banana apple" -> Output: "orange banana orange" | count=1 -> "orange banana apple"
rep1 = text.replace("apple", "orange")
rep2 = text.replace("apple", "orange", 1)

# .startswith(prefix) / .endswith(suffix): kiểm tra đầu/cuối (hỗ trợ truyền tuple nhiều lựa chọn!)
# Input : "photo.png" -> Output: True
ok1 = "photo.png".endswith((".jpg", ".png"))
# Input : "https://fpt.edu.vn" -> Output: True
ok2 = "https://fpt.edu.vn".startswith(("http://", "https://"))
```

---

## 4. Kiểm tra tính chất chuỗi (`is*`)

```python
# .isalpha(): chỉ gồm chữ cái (lưu ý: rỗng "" trả về False; dấu cách/số/dấu câu -> False)
# Input : "Hello" -> True | "Hello!" -> False | "" -> False
c1 = "Hello".isalpha()

# .isdigit() / .isdecimal() / .isnumeric(): kiểm tra chữ số
# MẸO IPv4: dùng s.isascii() and s.isdigit() để chặn số Unicode lạ như "²" hoặc "-5"
# Input : "123".isdigit() -> True | "-5".isdigit() -> False | "²".isdigit() -> True | "²".isascii() -> False
c2 = "123".isascii() and "123".isdigit()

# .isalnum(): chỉ gồm chữ cái hoặc chữ số (không dấu cách, không ký tự đặc biệt)
# Input : "item4" -> True | "item#4" -> False
c3 = "item4".isalnum()

# .isspace(): chỉ gồm khoảng trắng (\n, \t, ' ') và chuỗi không rỗng
# Input : "  \t\n" -> True | "" -> False
c4 = "  \t\n".isspace()

# .islower() / .isupper() / .istitle()
# Input : "abc1".islower() -> True | "ABC".isupper() -> True | "Hello World".istitle() -> True
c5 = "abc1".islower()
c6 = "ABC".isupper()
c7 = "Hello World".istitle()
```

---

## 5. Căn lề, Formatting & `str.maketrans` / Module `string`

```python
import string

# .zfill(width): đệm số 0 vào bên trái cho đủ độ dài
# Input : "42" -> Output: "00042"
z1 = "42".zfill(5)

# .center(width, fill) / .ljust / .rjust
# Input : "hi" -> Output: "**hi**"
z2 = "hi".center(6, "*")

# f-string làm tròn số thực & định dạng phần trăm
# Input : 2 / 3 -> Output: "0.67" | "66.67%"
f1 = f"{2 / 3:.2f}"
f2 = f"{2 / 3:.2%}"

# str.maketrans + .translate: xóa hàng loạt dấu câu cực nhanh (nhanh hơn vòng lặp replace!)
# Input : "Hello, world! It's 2026."
# Output: "Hello world Its 2026"
trans = str.maketrans("", "", string.punctuation)
clean_s = "Hello, world! It's 2026.".translate(trans)

# Các hằng số có sẵn trong module `string`
# string.ascii_lowercase -> "abcdefghijklmnopqrstuvwxyz"
# string.ascii_uppercase -> "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# string.digits          -> "0123456789"
# string.punctuation     -> '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
```
