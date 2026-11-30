import re

def longest_word_per_sentence(paragraph: str) -> list[str]:
    # Split paragraph into sentences using '.', '!', '?' as delimiters
    sentences = re.split(r'[.!?]+', paragraph)
    
    # Remove empty strings and strip whitespace
    sentences = [sentence.strip() for sentence in sentences if sentence.strip()]
    
    result = []
    
    for sentence in sentences:
        # Extract words (alphanumeric characters only)
        words = re.findall(r'[a-zA-Z]+', sentence)
        
        if not words:
            continue
            
        # Find the longest word (first one in case of tie)
        longest_word = max(words, key=len)
        result.append(longest_word)
    
    return result

if __name__ == "__main__":
    print(longest_word_per_sentence("AI is transforming industries. NLP is very powerful!"))
