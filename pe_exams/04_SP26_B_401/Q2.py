r"""
Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401) - Q2 (2 marks)

Write a program to compute the number of unique bigrams (two-word sequences) in a product description.
Example:
  Input:  "smart phone with smart features and smart design"
  Output: 7
"""


def count_unique_bigrams(text: str) -> int:
    words = text.lower().split()
    return len(set(zip(words[:], words[1:])))

if __name__ == "__main__":
    print(count_unique_bigrams("smart phone with smart features and smart design"))
