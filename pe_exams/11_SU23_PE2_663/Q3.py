r"""
Đề SU23 PE2 (nlp301-pe2-su-2023-663) - Q3 (3 marks)

Find all words with number of letters less than 4 in the given text and return them in decreasing order of frequency using `FreqDist`.
Example:
  Input: "He would also attend the opening ceremony for the construction of the U.S. Embassy complex in Cau Giay District, as well as meeting students, teachers and scientists at the Hanoi University of Science and Technology"
  Top frequent <4-char words: 'the' (4), 'of' (2), 'as' (2), 'and' (2), ...
"""


from nltk.tokenize import WordPunctTokenizer
from nltk.probability import FreqDist
import re

def short_words_freqdist(text: str) -> list[str]:
    # Tokenize the text into words
    tokenizer = WordPunctTokenizer()
    tokens = tokenizer.tokenize(text)
    
    # Filter words with less than 4 letters (only alphabetic characters)
    short_words = [word.lower() for word in tokens 
                   if re.match(r'^[a-zA-Z]+$', word) and len(word) < 4]
    
    # Create frequency distribution
    freq_dist = FreqDist(short_words)
    
    # Return words sorted by frequency (descending)
    return [word for word, freq in freq_dist.most_common()]

if __name__ == "__main__":
    print(short_words_freqdist("He would also attend the opening ceremony for the construction of the U.S. Embassy complex in Cau Giay District, as well as meeting students, teachers and scientists at the Hanoi University of Science and Technology"))
