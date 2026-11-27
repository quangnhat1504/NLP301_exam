r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q2 (2 marks)

Write a program that removes consecutive repeated words while preserving the original order. Comparison must be case-insensitive.
Example:
  Input:  "This this is is a simple simple simple test"
  Output: "This is a simple test"
"""


def remove_consecutive_words(text: str) -> str:
    res = []
    for w in text.split():
      if not res or w.lower() != res[-1].lower():
        res.append(w)
    return " ".join(res)

if __name__ == "__main__":
    print(repr(remove_consecutive_words("This this is is a simple simple simple test")))
