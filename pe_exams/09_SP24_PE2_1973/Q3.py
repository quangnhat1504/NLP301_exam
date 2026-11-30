r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q3 (3 marks)

Return the sorted list of unique words appearing in both `text` and `vocab` (each may be passed as str or list[str]).
Example:
  text  = 'a text and a vocabulary'
  vocab = 'a vocabulary'
  Output: ['a', 'vocabulary']
"""


def common_words(text: list[str] | str, vocab: list[str] | str) -> list[str]:
    # Convert inputs to lists of words if they are strings
    if isinstance(text, str):
        text_words = text.split()
    else:
        text_words = text
    
    if isinstance(vocab, str):
        vocab_words = vocab.split()
    else:
        vocab_words = vocab
    
    # Convert to sets to get unique words
    text_set = set(text_words)
    vocab_set = set(vocab_words)
    
    # Find intersection of both sets
    common = text_set & vocab_set
    
    # Return sorted list
    return sorted(list(common))


if __name__ == "__main__":
    print(common_words('a text and a vocabulary', 'a vocabulary'))
