# 02. List (`list`) Cheat Sheet

> Lưu ý: `list` là **mutable** (có thể thay đổi). Các method như `.append()`, `.sort()`, `.reverse()` sửa **trực tiếp tại chỗ** và trả về **`None`** (đừng viết `a = a.sort()`!).

---

## 1. Thêm, xóa & sửa phần tử

```python
nums = [10, 20, 30]

# .append(x): thêm 1 phần tử vào cuối list (in-place -> trả về None)
# Input : [10, 20, 30], x = 40
# Output: nums thành [10, 20, 30, 40]
nums.append(40)

# .extend(iterable): nối từng phần tử của iterable vào cuối list
# Input : [10, 20, 30, 40], [50, 60]
# Output: nums thành [10, 20, 30, 40, 50, 60]
nums.extend([50, 60])

# .insert(idx, x): chèn x vào vị trí idx
# Input : idx = 1, x = 15
# Output: nums thành [10, 15, 20, 30, 40, 50, 60]
nums.insert(1, 15)

# .pop([idx]): xóa và TRẢ VỀ phần tử ở vị trí idx (mặc định cuối list)
# Input : nums -> Output: last = 60, nums mất 60
last = nums.pop()

# .remove(x): xóa phần tử CÓ GIÁ TRỊ x ĐẦU TIÊN (nếu không có -> ValueError!)
# Input : nums, x = 15 -> Output: nums mất 15
nums.remove(15)

# .copy(): tạo bản sao nông (shallow copy), tránh sửa biến mới làm hỏng list cũ
# Input : [10, 20, 30, 40, 50] -> Output: bản sao độc lập [10, 20, 30, 40, 50]
clone = nums.copy()

# .clear(): xóa sạch mọi phần tử thành []
clone.clear()
```

---

## 2. Tìm kiếm, Đếm & Sắp xếp

```python
words = ["banana", "Apple", "cherry", "banana"]

# .count(x): đếm số lần x xuất hiện trong list
# Input : ["banana", "Apple", "cherry", "banana"], x = "banana" -> Output: 2
cnt = words.count("banana")

# .index(x[, start, end]): trả về index đầu tiên của x (không có -> ValueError!)
# Input : words, x = "Apple" -> Output: 1
idx = words.index("Apple")

# .sort(key=..., reverse=...) vs sorted(iterable, key=..., reverse=...)
# - .sort(): sửa trực tiếp list gốc, trả về None
# - sorted(): trả về LIST MỚI, giữ nguyên list gốc (dùng được cho mọi iterable: tuple, set, str, dict)
# Input : ["banana", "Apple", "cherry", "banana"]
# Output sorted ASCII (chữ hoa đứng trước chữ thường!): ['Apple', 'banana', 'banana', 'cherry']
s_ascii = sorted(words)
# Output sorted không phân biệt hoa/thường: ['Apple', 'banana', 'banana', 'cherry'] (hoặc với ['apple', 'Application'] -> ['apple', 'Application'])
s_ci = sorted(["Application", "apple"], key=str.lower)

# Sắp xếp nhiều tiêu chí bằng tuple key: độ dài giảm dần (-len), nếu bằng -> A-Z (w.lower())
# Input : ["cat", "apple", "bat"]
# Output: ['apple', 'bat', 'cat']
s_multi = sorted(["cat", "apple", "bat"], key=lambda w: (-len(w), w.lower()))

# .reverse(): đảo ngược list tại chỗ (trả về None) | [::-1]: tạo list đảo mới
# Input : [1, 2, 3] -> Output: [3, 2, 1]
rev_new = [1, 2, 3][::-1]
```

---

## 3. Slicing & List Comprehension

```python
arr = ["a", "b", "c", "d", "e"]

# arr[start:stop:step] (lấy từ start đến trước stop)
first_3 = arr[:3]      # Input: arr -> Output: ['a', 'b', 'c']
last_2 = arr[-2:]      # Input: arr -> Output: ['d', 'e']
every_2 = arr[::2]     # Input: arr -> Output: ['a', 'c', 'e']
reversed_arr = arr[::-1]  # Input: arr -> Output: ['e', 'd', 'c', 'b', 'a']

# List comprehension: lọc & biến đổi trong 1 dòng
# Input : ["Hello", "world", "AI", "2026"]
# Output: ['hello', 'world'] (chỉ lấy từ chữ cái độ dài >= 3, lowercase)
filtered = [w.lower() for w in ["Hello", "world", "AI", "2026"] if w.isalpha() and len(w) >= 3]

# Flatten list 2 chiều -> list 1 chiều
# Input : [[1, 2], [3, 4], [5]]
# Output: [1, 2, 3, 4, 5]
flat = [x for row in [[1, 2], [3, 4], [5]] for x in row]
```

---

## 4. Các mẫu kinh điển với `list` trong đề PE

```python
# 1. Stack pattern: xóa phần tử lặp LIỀN KỀ (dùng res[-1])
# Input : "aabbccaa" -> Output: ['a', 'b', 'c', 'a']
stack = []
for ch in "aabbccaa":
    if not stack or ch != stack[-1]:
        stack.append(ch)

# 2. Khởi tạo mảng 2 chiều (rows x cols) chứa set/list ĐỘC LẬP
# CẤM viết [[set()] * 3] * 2 vì mọi ô trỏ cùng 1 vùng nhớ!
# Input : rows = 2, cols = 3 -> Output: 2 hàng x 3 cột với 6 set riêng biệt
grid = [[set() for _ in range(3)] for _ in range(2)]
grid[0][1].add("cat")  # Chỉ ô (0, 1) thay đổi, ô (1, 1) vẫn là set()!

# 3. CẤM xóa phần tử trong list đang duyệt bằng index `pop(i)` -> hãy tạo list mới!
# Input : [1, 2, 3, 4] -> Output (chỉ giữ số lẻ): [1, 3]
odds = [x for x in [1, 2, 3, 4] if x % 2 != 0]
```
