r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q3 (3 marks)

Extract all words that contain at least one digit, contain only alphanumeric characters (no punctuation), and return them in order of appearance.
Example:
  Input:  "I bought 2apples and 3bananas but item#4 was missing"
  Output: ['2apples', '3bananas']
"""


def extract_alnum_with_digit(text: str) -> list[str]:
    if not text:
        return []
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]


if __name__ == "__main__":
    print(extract_alnum_with_digit("I bought 2apples and 3bananas but item#4 was missing"))
