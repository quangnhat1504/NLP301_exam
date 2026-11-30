import re

def search_sentences(paragraph: str, query: str) -> list[str]:
    # Split paragraph into sentences using period, question mark, or exclamation mark
    # Keep the delimiters to preserve original punctuation
    sentences = re.split(r'([.!?]+)', paragraph)
    
    # Reconstruct sentences properly by pairing text with their ending punctuation
    reconstructed_sentences = []
    for i in range(0, len(sentences) - 1, 2):
        sentence = sentences[i].strip()
        punctuation = sentences[i + 1]
        if sentence:
            reconstructed_sentences.append(sentence + punctuation)
    
    # Handle the case where there's a trailing sentence without punctuation
    if len(sentences) % 2 == 1 and sentences[-1].strip():
        reconstructed_sentences.append(sentences[-1].strip())
    
    # Create a regex pattern to match the query as a complete word (case-insensitive)
    pattern = r'\b' + re.escape(query.lower()) + r'\b'
    
    # Find all sentences containing the query word
    result = []
    for sentence in reconstructed_sentences:
        if re.search(pattern, sentence.lower()):
            result.append(sentence)
    
    return result

if __name__ == "__main__":
    print(search_sentences("Python is popular. NLP uses Python! Is Java useful?", "python"))
