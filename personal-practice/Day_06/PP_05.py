# Write a program to find the intersection of two sets.
def intersection_of_sets():
    # Step 1: Create two sets
    set_a = {10, 20, 30, 40}
    set_b = {30, 40, 50, 60}
    # set_a = {10,20,30,40}
    # set_b = {30,40,50,60}
    # Common elements between them = {30,40}

    print("Set A:", set_a)
    print("Set B:", set_b)

    # Step 2: Perform intersection operation
    intersection_set = set_a.intersection(set_b)
    # intersection() method keeps only the elements that exist in both sets.
    # Internally:
    # Compare each element of set_a against set_b.
    # 10 in set_b? No
    # 20 in set_b? No
    # 30 in set_b? Yes → keep it
    # 40 in set_b? Yes → keep it
    # Result = {30,40}

    print("Intersection of A and B:", intersection_set)


# Run the function
intersection_of_sets()

"""
📖 Paragraph Explanation (Big Picture):
1. We created two sets {10,20,30,40} and {30,40,50,60}.
2. Using intersection(), only the common elements between the two sets are selected.
3. The result is {30,40}.
4. Key learning: intersection() extracts the shared values across sets.
"""
