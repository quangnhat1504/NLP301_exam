r"""
NLP301 - THỰC HÀNH NGÀY 2 (PRACTICE DAY 2)
Chủ đề: LẮP GHÉP REGEX TỪ 4 TRỤC & TRÍCH XUẤT PATTERN (Nhóm 3 & Nhóm 4)
Chế độ: Examiner Grill Mode - Tự tay code hoàn thiện các hàm và chạy test.

Cách chạy:
    python practice_day2.py

================================================================================
4 TRỤC REGEX CỐT LÕI CẦN GHI NHỚ:
1. Character Classes:  \d (số), \w (chữ+số+_), \s (khoảng trắng), [^...] (phủ định)
2. Quantifiers:        ? (0 hoặc 1), * (0 hoặc nhiều), + (1 hoặc nhiều), {m, n}
3. Boundaries:         \b (ranh giới từ), ^ (bắt đầu chuỗi), $ (kết thúc chuỗi)
4. Groups:             (...) bắt giữ (capturing) vs (?:...) không bắt giữ (non-capturing)
   * Lưu ý sống còn: re.findall() khi gặp (...) sẽ CHỈ TRẢ VỀ nội dung trong ngoặc đơn!
================================================================================
"""

import re


# ==============================================================================
# BÀI 1: TRÍCH XUẤT EMAIL (Nhóm 3A - Đề SP26)
# Yêu cầu:
# - Nhận vào một đoạn text.
# - Trích xuất tất cả các địa chỉ email hợp lệ.
# - Định dạng: chứa ký tự chữ/số/dấu chấm/gạch ngang trước @, 
#   sau @ là tên miền có ít nhất 1 dấu chấm, phần mở rộng (tld) gồm các chữ cái.
# - Trả về: list[str] chứa các email theo thứ tự xuất hiện.
# - Ví dụ: "Contact test.user@fpt.edu.vn or admin@ai.org."
#          -> ['test.user@fpt.edu.vn', 'admin@ai.org']
# ==============================================================================
def extract_emails(text: str) -> list[str]:
    pattern = r'\b[\w.-]+@[\w.-]+\.[a-zA-Z]+'
    return re.findall(pattern,text)


# ==============================================================================
# BÀI 2: TRÍCH XUẤT @USERNAME (Nhóm 3B - Đề SP26)
# Yêu cầu:
# - Nhận vào một đoạn text (tin nhắn, tweet...).
# - Trích xuất tất cả username được tag theo quy tắc:
#     + Bắt đầu bằng ký tự '@'.
#     + Sau '@' chỉ gồm chữ cái và chữ số (A-Za-z0-9).
#     + KẾT QUẢ KHÔNG CHỨA KÝ TỰ '@'.
#     + KHÔNG CHỨA PHẦN TỬ TRÙNG LẶP.
#     + PHẢI GIỮ NGUYÊN THỨ TỰ xuất hiện đầu tiên.
# - Ví dụ: "Thanks @alice for update. Ask @bob and @alice tomorrow."
#          -> ['alice', 'bob']
# ==============================================================================
def extract_usernames(text: str) -> list[str]:
    pattern = r'@([a-zA-Z0-9]+)'
    temp = re.findall(pattern,text)
    res = []
    for word in temp: 
        if word not in res: 
            res.append(word)

    return res

# ==============================================================================
# BÀI 3: TRÍCH XUẤT $TAG MÃ CHỨNG KHOÁN / THẺ GIÁ (Nhóm 3C - Đề SP26)
# Yêu cầu:
# - Nhận vào một chuỗi text.
# - Trích xuất tất cả các mã tag bắt đầu bằng dấu '$' và ngay sau đó 
#   CHỈ GỒM CÁC CHỮ CÁI (A-Z, a-z), kết thúc ở ranh giới từ (\b).
# - GIỮ NGUYÊN cả ký tự '$' ở kết quả trả về.
# - Ví dụ: "Price of $AAPL and $TSLA is up, but not $100 or $usd123."
#          -> ['$AAPL', '$TSLA']
# ==============================================================================
def extract_tags(text: str) -> list[str]:
    pattern = r'\$[a-zA-Z]+\b'
    return re.findall(pattern,text)



# ==============================================================================
# BÀI 4: TỪ CHỈ GỒM CHỮ VÀ SỐ (ALPHANUMERIC) CÓ CHỨA ÍT NHẤT 1 SỐ (Nhóm 3D - Đề FA25)
# Yêu cầu:
# - Nhận vào một chuỗi text gồm các token cách nhau bởi khoảng trắng.
# - Lọc ra các từ thỏa mãn ĐỒNG THỜI 2 điều kiện:
#     1. Là chuỗi alphanumeric (chỉ gồm chữ và số, không chứa ký tự lạ/dấu câu).
#     2. Phải chứa ít nhất 1 chữ số (digit).
# - Lưu ý bẫy đề thi: Các token dính dấu đặc biệt như "item#4" hay "model_v1" PHẢI BỊ LOẠI.
# - Ví dụ: "IDs: item1 abc2 3xyz item#4 plain text 999"
#          -> ['item1', 'abc2', '3xyz', '999']
# ==============================================================================
def extract_alnum_with_digit(text: str) -> list[str]:
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]


# ==============================================================================
# BÀI 5: TRÍCH XUẤT CHỨC DANH CÔNG VIỆC (JOB TITLE) (Nhóm 3E - Đề SP26)
# Yêu cầu:
# - Trích xuất các cụm chức danh công việc thỏa mãn:
#     + Gồm từ 2 từ trở lên (mỗi từ cách nhau bằng 1 hoặc nhiều khoảng trắng).
#     + Mỗi từ phải bắt đầu bằng chữ hoa, các chữ cái tiếp theo là chữ thường (Title Case).
# - Lưu ý sống còn về Regex Group:
#     + Nếu dùng (...) để gom nhóm lặp lại thì re.findall() sẽ CHỈ TRẢ VỀ group đó.
#     + Bạn phải dùng Non-capturing group (?:...) để gom nhóm từ thứ hai trở đi!
# - Ví dụ: "We need a Data Scientist and a Senior Software Engineer right now."
#          -> ['Data Scientist', 'Senior Software Engineer']
# ==============================================================================
def extract_job_titles(text: str) -> list[str]:
    pattern = r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b'
    return re.findall(pattern,text)


# ==============================================================================
# BÀI 6: TÁCH ĐOẠN VĂN THÀNH CÁC CÂU GIỮ NGUYÊN DẤU KẾT CÂU (Nhóm 4C part 1 - Đề SU26)
# Yêu cầu:
# - Nhận vào một đoạn văn `paragraph`.
# - Tách thành danh sách các câu riêng biệt kết thúc bằng '.', '?', hoặc '!'.
# - Mỗi câu phải GIỮ NGUYÊN dấu kết câu của nó, và được loại bỏ khoảng trắng thừa 2 đầu (.strip()).
# - Bỏ qua các câu rỗng.
# - Ví dụ: "Python is awesome! Do you study NLP? Yes, I love it."
#          -> ['Python is awesome!', 'Do you study NLP?', 'Yes, I love it.']
# ==============================================================================
def split_sentences_keep_punctuation(paragraph: str) -> list[str]:
    pattern = r'[^.?!]+[.?!]'
    return [s.strip() for s in re.findall(pattern, paragraph) if s.strip()]


# ==============================================================================
# BÀI 7: TÌM CÂU CHỨA TỪ KHÓA TRỌN VẸN (DYNAMIC QUERY REGEX) (Nhóm 4C part 2 - Đề SU26)
# Yêu cầu:
# - Nhận vào một đoạn văn `paragraph` và một từ khóa `query`.
# - Tách đoạn văn thành các câu (giữ dấu câu giống Bài 6).
# - Trả về danh sách các câu CHỨA TỪ KHÓA `query` dưới dạng MỘT TỪ TRỌN VẸN (\b).
# - Không phân biệt hoa thường khi tìm kiếm (re.IGNORECASE).
# - Lưu ý: Để an toàn nếu query chứa ký tự đặc biệt, hãy dùng re.escape(query).
# - Ví dụ: paragraph = "Python is great. I love Pythonic code. Learn python now!"
#          query = "python"
#          -> ['Python is great.', 'Learn python now!']
#          (Câu "I love Pythonic code." KHÔNG được tính vì "Pythonic" không phải từ trọn vẹn "python")
# ==============================================================================
def search_sentences(paragraph: str, query: str) -> list[str]:
    patterns = r'[^.?!]+[.?!]'
    docs = [w.strip() for w in re.findall(patterns, paragraph) if w.strip()]
    return [s for s in docs if re.search(rf'\b{re.escape(query)}\b',s, re.I)]
            


# ==============================================================================
# BÀI 8: LỌC TỪ THEO TIỀN TỐ (PREFIX MATCHING) (Nhóm 4D - Đề SU26)
# Yêu cầu:
# - Nhận vào một danh sách các từ `words` và một chuỗi tiền tố `prefix`.
# - Lọc ra các từ BẮT ĐẦU bằng `prefix` (không phân biệt hoa thường).
# - Loại bỏ trùng lặp.
# - Sắp xếp kết quả theo thứ tự bảng chữ cái A-Z (không phân biệt hoa thường, key=str.lower).
# - Ví dụ: words = ["Prefix", "prepare", "Apple", "PREVIEW", "prevent", "prepare"]
#          prefix = "pre"
#          -> ['Prefix', 'prepare', 'PREVIEW', 'prevent']
# ==============================================================================
def match_prefix(words: list[str], prefix: str) -> list[str]:
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    return sorted(matched, key=str.lower) 
# ==============================================================================
# KHU VỰC TEST RUNNER (GIÁM THỊ CHẤM ĐIỂM)
# Chạy file này: python practice_day2.py
# ==============================================================================
if __name__ == "__main__":
    print(">>> ĐANG CHẤM BÀI THỰC HÀNH NGÀY 2 (REGEX 4 TRỤC) <<<\n")

    # Test Bài 1: extract_emails
    try:
        raw1 = "Contact test.user@fpt.edu.vn or admin@ai.org for assistance."
        res1 = extract_emails(raw1)
        assert res1 == ['test.user@fpt.edu.vn', 'admin@ai.org']
        assert extract_emails("No email here, just @username and website.com") == []
        print("[PASS] Bài 1: extract_emails")
    except Exception as e:
        print("[FAIL] Bài 1: extract_emails ->", e)

    # Test Bài 2: extract_usernames
    try:
        raw2 = "Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
        res2 = extract_usernames(raw2)
        assert res2 == ['alice', 'bob']
        assert extract_usernames("Hello world, no mention here.") == []
        print("[PASS] Bài 2: extract_usernames")
    except Exception as e:
        print("[FAIL] Bài 2: extract_usernames ->", e)

    # Test Bài 3: extract_tags
    try:
        raw3 = "Price of $AAPL and $TSLA is increasing. Ignore $100 and $usd123."
        res3 = extract_tags(raw3)
        assert res3 == ['$AAPL', '$TSLA']
        assert extract_tags("No valid stock tags $123 $12ab") == []
        print("[PASS] Bài 3: extract_tags")
    except Exception as e:
        print("[FAIL] Bài 3: extract_tags ->", e)

    # Test Bài 4: extract_alnum_with_digit
    try:
        raw4 = "IDs: item1 abc2 3xyz item#4 plain text 999 model_v2"
        res4 = extract_alnum_with_digit(raw4)
        assert res4 == ['item1', 'abc2', '3xyz', '999']
        print("[PASS] Bài 4: extract_alnum_with_digit")
    except Exception as e:
        print("[FAIL] Bài 4: extract_alnum_with_digit ->", e)

    # Test Bài 5: extract_job_titles
    try:
        raw5 = "We are hiring a Data Scientist, a Senior Software Engineer, and a Manager."
        res5 = extract_job_titles(raw5)
        assert res5 == ['Data Scientist', 'Senior Software Engineer']
        print("[PASS] Bài 5: extract_job_titles")
    except Exception as e:
        print("[FAIL] Bài 5: extract_job_titles ->", e)

    # Test Bài 6: split_sentences_keep_punctuation
    try:
        para6 = "Python is awesome! Do you study NLP? Yes, I love it."
        res6 = split_sentences_keep_punctuation(para6)
        assert res6 == ['Python is awesome!', 'Do you study NLP?', 'Yes, I love it.']
        print("[PASS] Bài 6: split_sentences_keep_punctuation")
    except Exception as e:
        print("[FAIL] Bài 6: split_sentences_keep_punctuation ->", e)

    # Test Bài 7: search_sentences
    try:
        para7 = "Python is great. I love Pythonic code. Learn python now! It helps you."
        res7 = search_sentences(para7, "python")
        assert res7 == ['Python is great.', 'Learn python now!']
        assert search_sentences(para7, "Java") == []
        print("[PASS] Bài 7: search_sentences")
    except Exception as e:
        print("[FAIL] Bài 7: search_sentences ->", e)

    # Test Bài 8: match_prefix
    try:
        words8 = ["Prefix", "prepare", "Apple", "PREVIEW", "prevent", "prepare"]
        res8 = match_prefix(words8, "pre")
        assert res8 == ['Prefix', 'prepare', 'prevent', 'PREVIEW']
        assert match_prefix(["cat", "dog"], "z") == []
        print("[PASS] Bài 8: match_prefix")
    except Exception as e:
        print("[FAIL] Bài 8: match_prefix ->", e)

    print("\n>>> HOÀN TẤT KIỂM THỬ NGÀY 2 <<<")
