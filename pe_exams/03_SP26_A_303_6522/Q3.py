r"""
Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522) - Q3 (3 marks)

Write a program that determines whether a tweet is spam based on word repetition (> 3 times).
Ignore case and punctuation; words are separated by spaces.
Example:
  Input:  "Buy now buy now buy now buy now amazing deal" -> True
  Input:  "I love learning natural language processing" -> False
"""


import re
from collections import Counter

def is_spam(tweet: str) -> bool:
    # Convert to lowercase and remove punctuation
    cleaned_tweet = re.sub(r'[^\w\s]', '', tweet.lower())
    
    # Split into words
    words = cleaned_tweet.split()
    
    # Count word frequencies
    word_counts = Counter(words)
    
    # Check if any word appears more than 3 times
    for count in word_counts.values():
        if count > 3:
            return True
    
    return False


if __name__ == "__main__":
    print(is_spam("Buy now buy now buy now buy now amazing deal"))
