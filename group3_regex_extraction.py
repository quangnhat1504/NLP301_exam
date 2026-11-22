import re

# 3A. Trích xuất email (chứa @ và ít nhất 1 dấu . sau @) (SP26)
def extract_emails(text: str) -> list[str]:
    return re.findall(r'[\w.-]+@[\w.-]+\.[a-zA-Z]+', text)

# 3B. Trích xuất @username (bỏ @, không trùng, GIỮ THỨ TỰ) (SP26)
def extract_usernames(text: str) -> list[str]:
    matches = re.findall(r'@([A-Za-z0-9]+)', text)
    return list(dict.fromkeys(matches))

# 3C. Trích xuất $tag chỉ gồm chữ cái sau $ (SP26)
def extract_tags(text: str) -> list[str]:
    return re.findall(r'\$[A-Za-z]+\b', text)

# 3D. Từ chỉ gồm chữ + số (alphanumeric) và có ít nhất 1 chữ số (FA25)
def extract_alnum_with_digit(text: str) -> list[str]:
    # Tách theo khoảng trắng trước để loại luôn các token dính ký tự lạ như "item#4"
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]

# 3E. Trích xuất Job Title viết hoa đầu mỗi từ, >= 2 từ (SP26)
def extract_job_titles(text: str) -> list[str]:
    return re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b', text)


if __name__ == "__main__":
    print("--- Demo Nhóm 3 ---")
    raw = "Contact test.user@fpt.edu.vn or admin@ai.org. Follow @alice, @bob, @alice. Price $AAPL, $TSLA. IDs: item1 abc2 3xyz item#4."
    print("extract_emails:", extract_emails(raw))
    print("extract_usernames:", extract_usernames(raw))
    print("extract_tags:", extract_tags(raw))
    print("extract_alnum_with_digit:", extract_alnum_with_digit(raw))
    jobs = "We are hiring a Data Scientist and a Senior Software Engineer today."
    print("extract_job_titles:", extract_job_titles(jobs))
