r"""
Đề SU23 PE2 (nlp301-pe2-su-2023-663) - Q2 (2 marks)

Write a Python NLTK program (WordPunctTokenizer) to split all punctuation into separate tokens.
Example:
  Input:  "Reset your password if you just can't remember your old one."
  Output: ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']
"""


def split_punctuation(text: str) -> list[str]:
    from nltk.tokenize import WordPunctTokenizer
    if not text:
        return []
    return WordPunctTokenizer().tokenize(text)


if __name__ == "__main__":
    print(split_punctuation("Reset your password if you just can't remember your old one."))
