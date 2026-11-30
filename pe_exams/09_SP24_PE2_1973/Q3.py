r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q3 (3 marks)

Return the sorted list of unique words appearing in both `text` and `vocab` (each may be passed as str or list[str]).
Example:
  text  = 'a text and a vocabulary'
  vocab = 'a vocabulary'
  Output: ['a', 'vocabulary']
"""


def common_words(text: list[str] | str, vocab: list[str] | str) -> list[str]:
    if not text or not vocab:
        return []
    t_words = text.split() if isinstance(text, str) else text
    v_words = vocab.split() if isinstance(vocab, str) else vocab
    return sorted(set(t_words) & set(v_words))


if __name__ == "__main__":
    print(common_words('a text and a vocabulary', 'a vocabulary'))
