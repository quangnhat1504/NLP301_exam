import re

def has_repeated_questions(text: str) -> bool:
    if not text:
        return False
    
    # Split text into sentences using regex to preserve the '?' character
    # This pattern splits on '?', but keeps the '?' in the resulting sentences
    sentences = re.split(r'(?<=\?)\s*', text)
    
    # Filter out empty strings and strip whitespace
    sentences = [sentence.strip() for sentence in sentences if sentence.strip()]
    
    # Find all sentences that end with '?'
    questions = []
    for sentence in sentences:
        if sentence.endswith('?'):
            questions.append(sentence.lower())  # Convert to lowercase for case-insensitive comparison
    
    # Check if any question appears more than once
    seen = set()
    for question in questions:
        if question in seen:
            return True
        seen.add(question)
    
    return False

if __name__ == "__main__":
    print(has_repeated_questions("Where is the library? What time does it open? Where is the library?"))
