r"""
Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) - Q2 (2 marks)

Extract the first 3 words from the given sentence.
Example:
  Input:  "She received the news of the discovery with equanimity"
  Output: ['She', 'received', 'the']
"""


def first_three_words(text: str) -> list[str]:
    # Split the text into words using whitespace as delimiter
    words = text.split()
    
    # Return the first 3 words, or all words if less than 3
    return words[:3]


if __name__ == "__main__":
    print(first_three_words("She received the news of the discovery with equanimity"))
