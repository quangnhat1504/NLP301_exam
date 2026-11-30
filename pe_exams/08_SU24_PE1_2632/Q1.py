r"""
Đề SU24 PE1 (nlp301c-su-2024-pe1-2632) - Q1 (2 marks)

Remove leading/trailing whitespace, split the sentence into words, and strip surrounding punctuation (.,!?"').
Example:
  Input:  "The quick brown fox jumps over the lazy dog"
  Output: ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog']
"""


def sentence_to_word_list(sentence: str) -> list[str]:
    if not sentence:
        return []
    punct = ".,!?\"'"
    return [cleaned for w in sentence.strip().split() if (cleaned := w.strip(punct))]


if __name__ == "__main__":
    print(sentence_to_word_list("The quick brown fox jumps over the lazy dog"))
