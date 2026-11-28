r"""
Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) - Q2 (2 marks)

Analyze a movie review and return all unique positive words from ['good', 'great', 'excellent', 'amazing', 'fantastic'].
Ignore case, no duplicates, preserve order of appearance.
Example:
  Input:  "The movie was amazing and the acting was excellent. Amazing story!"
  Output: ['amazing', 'excellent']
"""


def extract_positive_words(review: str) -> list[str]:
    pos_word = set(['good', 'great', 'excellent', 'amazing', 'fantastic'])
    import re 
    pattern = r'\b[a-zA-Z]+\b'
    if not review: 
      return []
    split_word = re.findall(pattern, review.lower())
    return list(dict.fromkeys([w for w in split_word if w in pos_word]))


if __name__ == "__main__":
    print(extract_positive_words("The movie was amazing and the acting was excellent. Amazing story!"))
