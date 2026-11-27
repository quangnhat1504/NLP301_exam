r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q4 (3 marks)

Write a program that determines whether a string is a valid IPv4 address. Every address must contain exactly four integer parts, each between 0 and 255.
Example:
  Input:  "192.168.1.25"
  Output: True
"""


def is_valid_ipv4(text: str) -> bool:
    parts = text.strip().split('.')
    return len(parts) == 4 and all(p.isascii()and p.isdigit() and 0 <= int(p) <= 255  for p in parts)
      


if __name__ == "__main__":
    print(is_valid_ipv4("192.168.1.225"))
