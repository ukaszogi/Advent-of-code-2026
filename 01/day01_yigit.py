from collections import Counter
from math import prod

def read_ids():
    """Read one integer id per line from input.txt."""
    with open('input.txt', 'r') as file:
        return [int(line) for line in file]

def extreme_products(ids, n=3):
    """Return the products of the n most and n least common IDs."""
    # distinct ids, most to least frequent
    ranked = [idx for idx, _ in Counter(ids).most_common()]
    return prod(ranked[:n]), prod(ranked[-n:])

if __name__ == "__main__":
    ids = read_ids()
    top, bottom = extreme_products(ids)
    print(top, bottom)
