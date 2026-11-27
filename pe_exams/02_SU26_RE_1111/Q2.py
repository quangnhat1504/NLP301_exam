r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q2 (2 marks)

Write a program to compute the term frequency of every word as count divided by total word count. Ignore case and punctuation and display words alphabetically with two decimal places.
Example:
  Input:  "Apple banana apple orange apple"
  Output: ['apple: 0.60', 'banana: 0.20', 'orange: 0.20']
"""


def term_frequency(text: str) -> list[str]:
    import re
    from collections import Counter 
    if not text: 
      return []
    pattern = r'\b\w+\b'
    text_clean = re.findall (pattern,text.lower())
    dic = Counter (text_clean)
    res = []
    for k,v in sorted(dic.items()): 
      res.append(f"{k}: {float(v/len(text_clean)):.2f}")
    return res

if __name__ == "__main__":
    for item in term_frequency("Apple banana apple orange apple") or []: print(item)
