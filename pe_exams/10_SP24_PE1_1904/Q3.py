import re

def extract_fpt_emails(text: str) -> list[str]:
    # Regular expression pattern to match email addresses with fpt.edu.vn domain
    pattern = r'\b[A-Za-z0-9._%+-]+@fpt\.edu\.vn\b'
    
    # Find all matches in the text
    matches = re.findall(pattern, text)
    
    return matches

if __name__ == "__main__":
    print(extract_fpt_emails("Please contact us at contact@fpt.edu.vn for further information. You can also give feedback at feedback@gmail.com"))
