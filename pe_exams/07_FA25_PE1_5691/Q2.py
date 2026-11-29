r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q2 (2 marks)

Extract all words longer than 5 characters (case-insensitive) without duplicates, preserving order of first appearance.
Example:
  Input:  "machine learning is fun and machine learning improves skills"
  Output: ['machine', 'learning', 'improves', 'skills']
"""


def extract_long_words(text: str) -> list[str]:
    import re
    if not text:
        return []
    words = re.findall(r'\b\w+\b', text.lower())
    return list(dict.fromkeys(w for w in words if len(w) > 5))


if __name__ == "__main__":
    print(extract_long_words("machine learning is fun and machine learning improves skills"))
