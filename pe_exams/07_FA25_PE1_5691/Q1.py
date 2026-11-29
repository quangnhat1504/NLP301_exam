r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q1 (2 marks)

Count the frequency of each word in a given text (ignoring case) and return a dictionary sorted alphabetically by word.
Example:
  Input:  "Cat dog cat Bird DOG bird dog"
  Output: {'bird': 2, 'cat': 2, 'dog': 3}
"""


def word_frequency(text: str) -> dict[str, int]:
    import re
    from collections import Counter
    if not text:
        return {}
    words = re.findall(r'\b\w+\b', text.lower())
    return dict(sorted(Counter(words).items()))


if __name__ == "__main__":
    print(word_frequency("Cat dog cat Bird DOG bird dog"))
