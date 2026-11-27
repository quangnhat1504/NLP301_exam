r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q1 (2 marks)

Write a Python program that removes leading and trailing spaces, replaces multiple spaces with a single space, and converts the text to sentence case.
Example:
  Input:  "   nATURAL     LANGUAGE     PROCESSING is FUN."
  Output: "Natural language processing is fun."
"""


def normalize_sentence_case(text: str) -> str:
    words = text.split()
    return " ".join(words).capitalize()


if __name__ == "__main__":
    print(repr(normalize_sentence_case("   nATURAL     LANGUAGE     PROCESSING is FUN.")))
