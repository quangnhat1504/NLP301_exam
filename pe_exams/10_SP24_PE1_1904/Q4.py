r"""
Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) - Q4 (3 marks)

Sort unique words in ascending order of their frequency.
Example: 10 occurrences of 'table' and 9 occurrences of 'chair' -> ['chair', 'table']
"""


def sort_by_frequency(words: list[str]) -> list[str]:
    # Count frequency of each word
    freq_dict = {}
    for word in words:
        freq_dict[word] = freq_dict.get(word, 0) + 1
    
    # Sort by frequency (ascending) and then by alphabetical order for ties
    sorted_words = sorted(freq_dict.keys(), key=lambda x: (freq_dict[x], x))
    
    return sorted_words


if __name__ == "__main__":
    print(sort_by_frequency(['table']*10 + ['chair']*9))
