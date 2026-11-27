r"""
Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401) - Q4 (3 marks)

Write a program that checks whether two chatbot responses are semantically identical in terms of word usage.
Ignore case, punctuation, and word order; compare based on word frequency.
Example:
  "AI will change the world" vs "the world will change AI" -> True
  "AI is powerful" vs "AI is very powerful" -> False
"""


def are_identical_word_usage(s1: str, s2: str) -> bool:
    import re
    from collections import Counter
    pattern = r'\b\w+\b'
    s1_clean = re.findall(pattern, s1.lower())
    s2_clean = re.findall(pattern, s2.lower())
    return Counter(s1_clean) == Counter(s2_clean)

if __name__ == "__main__":
    print(are_identical_word_usage("AI will change the world", "the world will change AI"))
