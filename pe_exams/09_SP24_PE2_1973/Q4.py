r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q4 (3 marks)

Initialize a 2D array of sets `word_vowels[l][v]` where l is word length and v is the number of vowels (a, e, i, o, u).
Example:
  word_list = "Write code to initialize an array and process a list of words".split()
"""


def build_word_vowels(word_list: list[str]) -> list[list[set[str]]]:
    if not word_list:
        return []
    vowels = set("aeiouAEIOU")
    words = [(w, len(w), sum(1 for c in w if c in vowels)) for w in word_list]
    l_max = max(l for _, l, _ in words)
    v_max = max(v for _, _, v in words)
    twoD_array = [[set() for _ in range(v_max + 1)] for _ in range(l_max + 1)]
    for w, l, v in words:
        twoD_array[l][v].add(w)
    return twoD_array

if __name__ == "__main__":
    wv = build_word_vowels("Write code to initialize an array and process a list of words".split()); print(wv[5][2] if wv else None)
