r"""
Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) - Q4 (3 marks)

Process social media captions and return the longest word in each sentence.
Sentences are separated by '.', '!', '?'; ignore punctuation; if tie -> return the first one.
Example:
  Input:  "AI is transforming industries. NLP is very powerful!"
  Output: ['transforming', 'powerful']
"""


def longest_word_per_sentence(paragraph: str) -> list[str]:
    import re
    if not paragraph:
        return []
    res = []
    for sentence in re.split(r'[.?!]+', paragraph):
        words = re.findall(r'\b\w+\b', sentence)
        if words:
            res.append(max(words, key=len))
    return res

if __name__ == "__main__":
    print(longest_word_per_sentence("AI is transforming industries. NLP is very powerful!"))
