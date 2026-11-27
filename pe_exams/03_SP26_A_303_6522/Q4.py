r"""
Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522) - Q4 (3 marks)

Write a program that extracts keywords from a sentence by removing common stopwords:
1. Convert to lowercase; 2. Remove (.,!?); 3. Split into words;
4. Remove ['the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an'];
5. Return remaining words in order of appearance.
Example:
  Input:  "AI is transforming the world and creating opportunities in technology"
  Output: ['ai', 'transforming', 'world', 'creating', 'opportunities', 'technology']
"""


def extract_keywords(sentence: str) -> list[str]:
    import re
    if not sentence: 
      return []
    remove_word = ['the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an']
    words = re.sub(r'[.?!,]','', sentence.lower()).split()
    return [w for w in words if w not in remove_word]


if __name__ == "__main__":
    print(extract_keywords("AI is transforming the world and creating opportunities in technology"))
