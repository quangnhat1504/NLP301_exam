r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q1 (2 marks)

Write a program to calculate the Jaccard similarity between two sentences using unique lowercase words and ignoring punctuation. Round the result to two decimal places.
Example:
  Sentence 1: "I love natural language processing"
  Sentence 2: "I love language models"
  Output: 0.50 (0.5)
"""


import re
from typing import Set

def jaccard_similarity(s1: str, s2: str) -> float:
    # Convert to lowercase and extract words (alphanumeric characters only)
    def get_words(sentence: str) -> Set[str]:
        # Extract alphanumeric words and convert to lowercase
        words = re.findall(r'[a-zA-Z0-9]+', sentence.lower())
        return set(words)
    
    # Get unique words for both sentences
    words1 = get_words(s1)
    words2 = get_words(s2)
    
    # Calculate Jaccard similarity: |A ∩ B| / |A ∪ B|
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    # Handle edge case where both sentences are empty
    if len(union) == 0:
        return 0.0
    
    similarity = len(intersection) / len(union)
    return round(similarity, 2)


if __name__ == "__main__":
    print(f"{jaccard_similarity('I love natural language processing', 'I love language models'):.2f}")
