r"""
Đề SU24 PE1 (nlp301c-su-2024-pe1-2632) - Q4 (3 marks)

Sort all words in a sentence alphabetically and join them back with spaces.
Example:
  Input:  "the quick brown fox jumps over the lazy dog"
  Output: "brown dog fox jumps lazy over quick the the"
"""


def sort_sentence(sentence: str) -> str:
    import re
    if not sentence:
        return ""
    words = re.findall(r'\b\w+\b', sentence)
    return " ".join(sorted(words))


if __name__ == "__main__":
    print(repr(sort_sentence("the quick brown fox jumps over the lazy dog")))
