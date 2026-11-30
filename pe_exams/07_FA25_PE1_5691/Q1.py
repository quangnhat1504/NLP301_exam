r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q1 (2 marks)

Count the frequency of each word in a given text (ignoring case) and return a dictionary sorted alphabetically by word.
Example:
  Input:  "Cat dog cat Bird DOG bird dog"
  Output: {'bird': 2, 'cat': 2, 'dog': 3}
"""


def word_frequency(text: str) -> dict[str, int]:
    # Convert text to lowercase
    text = text.lower()
    
    # Split the text into words
    words = text.split()
    
    # Count frequency of each word
    freq_dict = {}
    for word in words:
        if word in freq_dict:
            freq_dict[word] += 1
        else:
            freq_dict[word] = 1
    
    # Sort the dictionary alphabetically by key
    sorted_freq_dict = dict(sorted(freq_dict.items()))
    
    return sorted_freq_dict


if __name__ == "__main__":
    print(word_frequency("Cat dog cat Bird DOG bird dog"))
