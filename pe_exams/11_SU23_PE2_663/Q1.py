r"""
Đề SU23 PE2 (nlp301-pe2-su-2023-663) - Q1 (2 marks)

Define a function `percent(word, text)` that calculates how often a given word occurs in a text and expresses the result as a percentage (rounded to 2 decimal places).
Example: word="the", text="the cat and the dog" -> 40.0
"""


def percent(word: str, text: str) -> float:
    import re
    if not text or not word:
        return 0.0
    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        return 0.0
    return round(words.count(word.lower()) * 100 / len(words), 2)


if __name__ == "__main__":
    print(percent("the", "the cat and the dog"))
