import re

def extract_usernames(text: str) -> list[str]:
    # Find all potential usernames (starting with @ followed by letters and digits)
    pattern = r'@([a-zA-Z0-9]+)'
    matches = re.findall(pattern, text)
    
    # Remove duplicates while preserving order
    seen = set()
    result = []
    for username in matches:
        if username not in seen:
            seen.add(username)
            result.append(username)
    
    return result

if __name__ == "__main__":
    print(extract_usernames("Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."))
