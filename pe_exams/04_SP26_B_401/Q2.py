r"""
Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401) - Q2 (2 marks)

Write a program to compute the number of unique bigrams (two-word sequences) in a product description.
Example:
  Input:  "smart phone with smart features and smart design"
  Output: 7
"""


def count_unique_bigrams(text: str) -> int:
    # Handle empty input
    if not text or not isinstance(text, str):
        return 0
    
    # Split text into words
    words = text.strip().split()
    
    # Handle cases with less than 2 words
    if len(words) < 2:
        return 0
    
    # Generate all bigrams as tuples
    bigrams = []
    for i in range(len(words) - 1):
        bigrams.append((words[i], words[i + 1]))
    
    # Count unique bigrams using set
    unique_bigrams = set(bigrams)
    
    return len(unique_bigrams)


if __name__ == "__main__":
    print(count_unique_bigrams("smart phone with smart features and smart design"))
