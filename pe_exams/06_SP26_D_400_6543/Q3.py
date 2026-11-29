r"""
Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) - Q3 (3 marks)

Extract all valid job titles from a recruitment post (starts with uppercase letter, contains only letters and spaces, at least 2 words long).
Example:
  Input:  "We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"
  Output: ['Data Scientist', 'Software Engineer', 'Junior Developer']
"""


def extract_job_titles(text: str) -> list[str]:
    import re
    if not text:
        return []
    return re.findall(r'\b[A-Z][a-zA-Z]+(?: +[A-Z][a-zA-Z]+)+\b', text)

if __name__ == "__main__":
    print(extract_job_titles("We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"))
