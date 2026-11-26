r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q3 (3 marks)

Write a program to split a paragraph into sentences using period, question mark, or exclamation mark. Return all sentences containing a query word as a complete word, case-insensitively.
Example:
  Paragraph: "Python is popular. NLP uses Python! Is Java useful?"
  Query: "python"
  Output: ['Python is popular.', 'NLP uses Python!']
"""


def search_sentences(paragraph: str, query: str) -> list[str]:
    # TODO: Code của bạn ở đây
    pass


if __name__ == "__main__":
    print(search_sentences("Python is popular. NLP uses Python! Is Java useful?", "python"))
