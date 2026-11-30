r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q1 (2 marks)

Convert nationality adjectives like Canadian and Australian to the corresponding country nouns Canada and Australia.
Note: Handle whitespace like ' Canadian' in the sample input!
Example:
  Input:  ['Argentinian', 'Australian', ' Canadian']
  Output: ['Argentina', 'Australia', 'Canada']
"""


def convert_nationalities(adjectives: list[str]) -> list[str]:
    # Dictionary mapping nationality adjectives to country names
    nationality_map = {
        'Canadian': 'Canada',
        'Australian': 'Australia',
        'Argentinian': 'Argentina'
    }
    
    result = []
    for adj in adjectives:
        # Strip whitespace from the adjective
        stripped_adj = adj.strip()
        
        # If the stripped adjective is in our map, use the mapping
        if stripped_adj in nationality_map:
            result.append(nationality_map[stripped_adj])
        else:
            # If not found in map, keep the original (but stripped)
            result.append(stripped_adj)
    
    return result


if __name__ == "__main__":
    print(convert_nationalities(['Argentinian', 'Australian', ' Canadian']))
