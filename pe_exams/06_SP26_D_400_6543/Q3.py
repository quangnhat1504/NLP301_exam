import re

def extract_job_titles(text: str) -> list[str]:
    # Find all potential job titles using regex pattern
    # Pattern looks for sequences starting with uppercase letter, containing letters and spaces, at least 2 words
    pattern = r'\b[A-Z][a-zA-Z\s]*[A-Z][a-zA-Z\s]*\b'
    
    matches = re.findall(pattern, text)
    
    result = []
    for match in matches:
        cleaned = match.strip()
        if not cleaned:
            continue
            
        # Split into words and validate
        words = cleaned.split()
        if len(words) >= 2 and all(word.isalpha() for word in words):
            result.append(cleaned)
    
    # Remove duplicates while preserving order
    seen = set()
    final_result = []
    for title in result:
        if title not in seen:
            seen.add(title)
            final_result.append(title)
    
    return final_result
