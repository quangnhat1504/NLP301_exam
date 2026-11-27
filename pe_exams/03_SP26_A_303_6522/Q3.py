r"""
Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522) - Q3 (3 marks)

Write a program that determines whether a tweet is spam based on word repetition (> 3 times).
Ignore case and punctuation; words are separated by spaces.
Example:
  Input:  "Buy now buy now buy now buy now amazing deal" -> True
  Input:  "I love learning natural language processing" -> False
"""


def is_spam(tweet: str) -> bool:
    from collections import Counter 
    import re
    if not tweet: 
      return False
    pattern = r'\b\w+\b'
  
    words = re.findall(pattern, tweet.lower())
    return any(c>3 for c in Counter(words).values())

if __name__ == "__main__":
    print(is_spam("Buy now buy now buy now buy now amazing deal"))
