import re

def extract_emails(text: str) -> list[str]:
    # Pattern explanation:
    # [a-zA-Z0-9._%+-]+ - one or more alphanumeric characters, dots, underscores, percent signs, plus signs, or hyphens
    # @ - literal @ symbol
    # [a-zA-Z0-9.-]+ - one or more alphanumeric characters, dots, or hyphens
    # \. - literal dot
    # [a-zA-Z]{2,} - at least two alphabetic characters (for the domain extension)
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)

if __name__ == "__main__":
    print(extract_emails("Please contact us at support@fpt.com or admin@khoahoc.org for assistance."))
