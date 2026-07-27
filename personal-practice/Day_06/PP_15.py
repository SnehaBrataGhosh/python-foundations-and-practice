# Write a program to sort a dictionary by its values.
def sort_dict_by_values():
    # Step 1: Create dictionary
    scores = {"A": 50, "B": 20, "C": 90, "D": 40}
    print("Original dictionary:", scores)

    # Step 2: Sort by values using sorted()
    sorted_dict = dict(sorted(scores.items(), key=lambda item: item[1]))
    # Explanation:
    # scores.items() → [("A",50),("B",20),("C",90),("D",40)]
    # key=lambda item: item[1] → sort by value part
    # Sorted order = [("B",20),("D",40),("A",50),("C",90)]
    # dict() rebuilds dictionary from sorted pairs.

    print("Sorted dictionary by values:", sorted_dict)


# Run function
sort_dict_by_values()

"""
📖 Paragraph Explanation:
1. We sorted dictionary items based on values, not keys.
2. Used lambda item: item[1] → tells sorted() to use values.
3. Result = {"B":20,"D":40,"A":50,"C":90}.
4. Key learning: sorted() always returns a list of tuples, so we rebuild dictionary using dict().
"""
