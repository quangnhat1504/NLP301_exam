r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q1 (2 marks)

Write a program to calculate the Jaccard similarity between two sentences using unique lowercase words and ignoring punctuation. Round the result to two decimal places.
Example:
  Sentence 1: "I love natural language processing"
  Sentence 2: "I love language models"
  Output: 0.50 (0.5)
"""


def jaccard_similarity(s1: str, s2: str) -> float:
    import re
    if not s1 or not s2: 
      return 0
    pattern = r'\b\w+\b'
  
    s1_clean = re.findall(pattern, s1.lower())
    s2_clean = re.findall(pattern, s2.lower())
    union = set(s1_clean) | set(s2_clean) 
    
    return round(len(set(s1_clean) & set(s2_clean)) /len(union), 2) if union else 0


if __name__ == "__main__":
    print(f"{jaccard_similarity('I love natural language processing', 'I love language models'):.2f}")
