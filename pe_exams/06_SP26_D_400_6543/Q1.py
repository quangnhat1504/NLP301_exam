r"""
Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) - Q1 (2 marks)

Count how many words in a customer feedback contain all lowercase letters only.
Example:
  Input:  "This product is amazing and works Perfectly."
  Output: 5
"""


def count_lowercase_words(text: str) -> int:
    import re
    if not text:
        return 0
    return len(re.findall(r'\b[a-z]+\b', text))

if __name__ == "__main__":
    print(count_lowercase_words("This product is amazing and works Perfectly."))
