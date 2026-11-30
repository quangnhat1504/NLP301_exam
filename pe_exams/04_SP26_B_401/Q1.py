import re

def clean_system_log(text: str) -> str:
    # Remove all digits from the text
    no_digits = re.sub(r'\d', '', text)
    
    # Normalize spaces (replace multiple spaces with single space and strip)
    normalized = re.sub(r'\s+', ' ', no_digits).strip()
    
    return normalized

if __name__ == "__main__":
    print(repr(clean_system_log("Error404 occurred at 10:45 on server123")))
