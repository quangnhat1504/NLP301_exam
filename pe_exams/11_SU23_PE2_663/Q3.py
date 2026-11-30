r"""
Đề SU23 PE2 (nlp301-pe2-su-2023-663) - Q3 (3 marks)

Find all words with number of letters less than 4 in the given text and return them in decreasing order of frequency using `FreqDist`.
Example:
  Input: "He would also attend the opening ceremony for the construction of the U.S. Embassy complex in Cau Giay District, as well as meeting students, teachers and scientists at the Hanoi University of Science and Technology"
  Top frequent <4-char words: 'the' (4), 'of' (2), 'as' (2), 'and' (2), ...
"""


def short_words_freqdist(text: str) -> list[str]:
    import re
    from nltk import FreqDist
    if not text:
        return []
    short_words = [w for w in re.findall(r'\b[a-zA-Z]+\b', text) if len(w) < 4]
    fdist = FreqDist(short_words)
    return [w for w, _ in fdist.most_common()]


if __name__ == "__main__":
    print(short_words_freqdist("He would also attend the opening ceremony for the construction of the U.S. Embassy complex in Cau Giay District, as well as meeting students, teachers and scientists at the Hanoi University of Science and Technology"))
