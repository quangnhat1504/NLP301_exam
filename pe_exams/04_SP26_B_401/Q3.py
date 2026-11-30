import re

def extract_forum_tags(text: str) -> list[str]:
    # Find all patterns that start with $ followed by one or more letters
    pattern = r'\$[a-zA-Z]+'
    return re.findall(pattern, text)

if __name__ == "__main__":
    print(extract_forum_tags("Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"))
