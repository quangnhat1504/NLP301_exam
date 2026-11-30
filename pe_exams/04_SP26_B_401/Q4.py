import re
from collections import Counter

def are_identical_word_usage(s1: str, s2: str) -> bool:
    # Convert to lowercase and extract words (alphanumeric characters only)
    def get_words(text):
        # Extract alphanumeric characters and convert to lowercase
        words = re.findall(r'[a-zA-Z0-9]+', text.lower())
        return words
    
    # Get word lists for both strings
    words1 = get_words(s1)
    words2 = get_words(s2)
    
    # Create frequency counters for both word lists
    counter1 = Counter(words1)
    counter2 = Counter(words2)
    
    # Compare the frequency counters
    return counter1 == counter2

if __name__ == "__main__":
    print(are_identical_word_usage("AI will change the world", "the world will change AI"))
