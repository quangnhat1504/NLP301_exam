r"""
Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) - Q4 (3 marks)

Sort unique words in ascending order of their frequency.
Example: 10 occurrences of 'table' and 9 occurrences of 'chair' -> ['chair', 'table']
"""


def sort_by_frequency(words: list[str]) -> list[str]:
    from collections import Counter
    if not words: 
        return []
    count_frequency = Counter(words)
    return sorted(count_frequency, key = lambda x: count_frequency[x])


if __name__ == "__main__":
    print(sort_by_frequency(['table']*10 + ['chair']*9))
