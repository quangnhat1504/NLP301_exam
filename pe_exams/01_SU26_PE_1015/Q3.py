r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q3 (3 marks)

Write a program that counts how many words have each length. Ignore punctuation and display the result in ascending order of word length.
Example:
  Input:  "AI makes language processing easier"
  Output: {2: 1, 4: 1, 5: 1, 8: 1, 10: 1}
"""


def word_length_counts(text: str) -> dict[int, int]:
    import re
    from collections import Counter 
    patterns  = r'\b[a-zA-Z]+\b'
    words = re.findall(patterns,text.lower())
    dic = {}
    for w in words: 
      dic[len(w)] = dic.get(len(w), 0) + 1

    return dict(sorted(dic.items()))
if __name__ == "__main__":
    print(word_length_counts("AI makes language processing easier"))
