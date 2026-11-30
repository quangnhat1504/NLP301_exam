r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q4 (3 marks)

Given a list of words and a prefix. Write a program that returns matching words alphabetically without duplicates. Matching must be case-insensitive.
Example:
  Words: ['apple', 'Application', 'apply', 'banana', 'apple']
  Prefix: "app"
  Output: ['apple', 'Application', 'apply']
"""


def match_prefix(words: list[str], prefix: str) -> list[str]:
    # Convert prefix to lowercase for case-insensitive comparison
    prefix_lower = prefix.lower()
    
    # Use a set to store unique matching words
    matches = set()
    
    # Check each word
    for word in words:
        # Compare lowercase version of word with lowercase prefix
        if word.lower().startswith(prefix_lower):
            matches.add(word)
    
    # Convert back to list and sort alphabetically (case-insensitive)
    return sorted(list(matches), key=str.lower)


if __name__ == "__main__":
    print(match_prefix(["apple", "Application", "apply", "banana", "apple"], "app"))
