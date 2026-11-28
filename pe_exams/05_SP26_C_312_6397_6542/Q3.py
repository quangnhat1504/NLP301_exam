r"""
Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) - Q3 (3 marks)

Extract all capitalized words from a news headline (starts with uppercase letter, remaining letters lowercase as in sample output: 'AI' is excluded).
Example:
  Input:  "Apple announces new AI System in California"
  Output: ['Apple', 'System', 'California']
"""


def extract_capitalized_words(headline: str) -> list[str]:
    import re
    if not headline: 
      return []
    pattern = r'\b[A-Z][a-z]+\b'
    words= re.findall(pattern, headline)
    return words
    


if __name__ == "__main__":
    print(extract_capitalized_words("Apple announces new AI System in California"))
