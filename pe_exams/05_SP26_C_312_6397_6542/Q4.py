r"""
Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) - Q4 (3 marks)

Determine whether a chatbot conversation contains repeated questions (same sentence ending with '?' appearing more than once, ignore case).
Example:
  "Where is the library? What time does it open? Where is the library?" -> True
  "How are you? What is your name?" -> False
"""


def has_repeated_questions(text: str) -> bool:
    import re
    if not text: 
      return False
    pattern = r'[^.?!]+\?'
    questions = re.findall(pattern, text)
    normalize = [re.sub(r'\s+', " ", q.strip().lower()) for q in questions]
    return len(normalize) != len(set(normalize))


if __name__ == "__main__":
    print(has_repeated_questions("Where is the library? What time does it open? Where is the library?"))
