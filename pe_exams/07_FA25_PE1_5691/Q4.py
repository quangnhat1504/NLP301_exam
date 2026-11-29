r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q4 (3 marks)

Check whether a given sentence is an isogram (no letter is repeated, ignoring case and non-alphabetic characters).
Example:
  "learning" -> False
  "lamp"     -> True
"""


def is_isogram(sentence: str) -> bool:
    import re
    letters = re.findall(r'[a-z]', sentence.lower())
    return len(letters) == len(set(letters))


if __name__ == "__main__":
    print(is_isogram("Six-year-old"), is_isogram("lamp"))
