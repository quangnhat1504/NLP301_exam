r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q4 (3 marks)

Check whether a given sentence is an isogram (no letter is repeated, ignoring case and non-alphabetic characters).
Example:
  "learning" -> False
  "lamp"     -> True
"""


def is_isogram(sentence: str) -> bool:
    # Convert to lowercase and filter only alphabetic characters
    letters = [char.lower() for char in sentence if char.isalpha()]
    
    # Check if there are any repeated letters
    seen = set()
    for letter in letters:
        if letter in seen:
            return False
        seen.add(letter)
    
    return True


if __name__ == "__main__":
    print(is_isogram("learning"), is_isogram("lamp"))
