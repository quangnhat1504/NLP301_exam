import re

# 4A. Khử trùng lặp GIỮ THỨ TỰ (dùng chung cho mọi bài)
def unique_preserve_order(items: list) -> list:
    return list(dict.fromkeys(items))

# 4B. Loại bỏ Stopwords cố định (SP26)
def extract_keywords(sentence: str, stopwords: list[str]) -> list[str]:
    stop_set = set(stopwords)  # Chuyển sang set để tra cứu O(1)
    cleaned = re.sub(r'[.,!?]', '', sentence.lower())
    return [w for w in cleaned.split() if w not in stop_set]

# 4C. Tách đoạn thành câu (giữ dấu . ? !) & lọc câu chứa từ khóa trọn vẹn (SU26)
def search_sentences(paragraph: str, query: str) -> list[str]:
    sentences = [s.strip() for s in re.findall(r'[^.!?]+[.!?]?', paragraph) if s.strip()]
    pattern = re.compile(rf'\b{re.escape(query)}\b', re.IGNORECASE)
    return [s for s in sentences if pattern.search(s)]

# 4D. Lọc từ theo Prefix (không phân biệt hoa thường, khử trùng, sort A-Z theo lower) (SU26)
def match_prefix(words: list[str], prefix: str) -> list[str]:
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    return sorted(matched, key=str.lower)


if __name__ == "__main__":
    print("--- Demo Nhóm 4 ---")
    items = ["apple", "banana", "apple", "cherry", "banana"]
    print("unique_preserve_order:", unique_preserve_order(items))

    sent = "This is a great tutorial on Natural Language Processing."
    stops = ["this", "is", "a", "on"]
    print("extract_keywords:", extract_keywords(sent, stops))

    para = "Python is awesome! Do you study NLP? Python powers AI models."
    print("search_sentences ('Python'):", search_sentences(para, "Python"))

    word_list = ["Prefix", "prepare", "Apple", "PREVIEW", "prevent", "prepare"]
    print("match_prefix ('pre'):", match_prefix(word_list, "pre"))
