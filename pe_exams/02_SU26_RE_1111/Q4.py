r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q4 (3 marks)

Given a list of words and a prefix. Write a program that returns matching words alphabetically without duplicates. Matching must be case-insensitive.
Example:
  Words: ['apple', 'Application', 'apply', 'banana', 'apple']
  Prefix: "app"
  Output: ['apple', 'Application', 'apply']
"""

from collections import Counter
def match_prefix(words: list[str], prefix: str) -> list[str]:
    import re 
    p = prefix.lower()
    matched = dict.fromkeys(w for w in words if w.lower().startswith(p))
    return sorted(matched, key = str.lower)


if __name__ == "__main__":
    print(match_prefix(["apple", "Application", "apply", "banana", "apple"], "app"))
