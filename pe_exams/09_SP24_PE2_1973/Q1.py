r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q1 (2 marks)

Convert nationality adjectives like Canadian and Australian to the corresponding country nouns Canada and Australia.
Note: Handle whitespace like ' Canadian' in the sample input!
Example:
  Input:  ['Argentinian', 'Australian', ' Canadian']
  Output: ['Argentina', 'Australia', 'Canada']
"""


def convert_nationalities(adjectives: list[str]) -> list[str]:
    if not adjectives:
        return []
    countries = {
        "Argentinian": "Argentina",
        "Australian": "Australia",
        "Canadian": "Canada",
        "American": "United States",
        "British": "United Kingdom",
        "Chinese": "China",
        "French": "France",
        "German": "Germany",
        "Indian": "India",
        "Italian": "Italy",
        "Japanese": "Japan",
        "Korean": "Korea",
        "Russian": "Russia",
        "Spanish": "Spain",
        "Vietnamese": "Vietnam",
        "Brazilian": "Brazil",
        "Mexican": "Mexico",
    }
    return [countries.get(adj.strip(), adj.strip()) for adj in adjectives]


if __name__ == "__main__":
    print(convert_nationalities(['Argentinian', 'Australian', ' Canadian']))
