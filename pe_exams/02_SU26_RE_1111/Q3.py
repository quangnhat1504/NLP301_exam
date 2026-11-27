r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q3 (3 marks)

Write a program to split a paragraph into sentences using period, question mark, or exclamation mark. Return all sentences containing a query word as a complete word, case-insensitively.
Example:
  Paragraph: "Python is popular. NLP uses Python! Is Java useful?"
  Query: "python"
  Output: ['Python is popular.', 'NLP uses Python!']
"""


def search_sentences(paragraph: str, query: str) -> list[str]:
    import re
    if not paragraph or not query: 
      return []
    query_clean = rf'\b{re.escape(query)}\b'
    split_paragraph = re.findall(f'[^.?!]+[.?!]?', paragraph)
    # res = []
    # for sentence in split_paragraph: 
    #   if re.match(query_clean, sentence, re.I):
    #     res.append(sentence)
    return [sentence.strip() for sentence in split_paragraph if re.search(query_clean, sentence, re.I)]

if __name__ == "__main__":
    print(search_sentences("Python is popular. NLP uses Python! Is Java useful?", "python"))
