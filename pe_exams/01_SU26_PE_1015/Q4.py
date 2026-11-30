r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q4 (3 marks)

Write a program that determines whether a string is a valid IPv4 address. Every address must contain exactly four integer parts, each between 0 and 255.
Example:
  Input:  "192.168.1.25"
  Output: True
"""


def is_valid_ipv4(text: str) -> bool:
    # Check if the input is a string
    if not isinstance(text, str):
        return False
    
    # Split the text by dots
    parts = text.split('.')
    
    # Check if there are exactly 4 parts
    if len(parts) != 4:
        return False
    
    # Check each part
    for part in parts:
        # Check if part is empty
        if not part:
            return False
        
        # Check if part contains only digits
        if not part.isdigit():
            return False
        
        # Check for leading zeros (except for "0" itself)
        if len(part) > 1 and part[0] == '0':
            return False
        
        # Convert to integer and check range
        num = int(part)
        if num < 0 or num > 255:
            return False
    
    return True


if __name__ == "__main__":
    print(is_valid_ipv4("192.168.1.225"))
