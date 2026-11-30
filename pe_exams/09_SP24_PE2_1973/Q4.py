r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q4 (3 marks)

Initialize a 2D array of sets `word_vowels[l][v]` where l is word length and v is the number of vowels (a, e, i, o, u).
Example:
  word_list = "Write code to initialize an array and process a list of words".split()
"""


def build_word_vowels(word_list: list[str]) -> list[list[set[str]]]:
    # Define vowels
    vowels = set('aeiouAEIOU')
    
    # Find maximum length and maximum number of vowels
    max_length = max(len(word) for word in word_list) if word_list else 0
    max_vowels = max(sum(1 for c in word if c in vowels) for word in word_list) if word_list else 0
    
    # Initialize 2D array of sets
    word_vowels = [[set() for _ in range(max_vowels + 1)] for _ in range(max_length + 1)]
    
    # Process each word
    for word in word_list:
        length = len(word)
        vowel_count = sum(1 for c in word if c in vowels)
        word_vowels[length][vowel_count].add(word)
    
    return word_vowels


if __name__ == "__main__":
    wv = build_word_vowels("Write code to initialize an array and process a list of words".split()); print(wv[5][2] if wv else None)
