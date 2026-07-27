# Check if a set is a subset of another set.
def check_subset():
    # Step 1: Define two sets
    set_a = {1, 2, 3}
    set_b = {1, 2, 3, 4, 5}
    # Here, set_a has elements 1,2,3
    # set_b has {1,2,3,4,5}

    print("Set A:", set_a)
    print("Set B:", set_b)

    # Step 2: Check if set_a is subset of set_b
    is_subset = set_a.issubset(set_b)
    # issubset() returns True if every element of set_a is present in set_b.
    # Check:
    # 1 in set_b? Yes
    # 2 in set_b? Yes
    # 3 in set_b? Yes
    # All are found → True

    print("Is A a subset of B?", is_subset)


# Run function
check_subset()

"""
📖 Paragraph Explanation:
1. Subset means: every element of one set exists in another.
2. We checked {1,2,3} ⊆ {1,2,3,4,5} → this is True.
3. Key learning: issubset() directly checks subset relations in Python.
"""
