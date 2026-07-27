# Write a program to find the union of two sets.
def union_of_sets():
    # Step 1: Create two sets
    # Sets in Python are collections of unique elements (unordered, no duplicates).
    set_a = {1, 2, 3, 4}
    set_b = {3, 4, 5, 6}
    # Here:
    # set_a = {1, 2, 3, 4}
    # set_b = {3, 4, 5, 6}
    # Notice that 3 and 4 appear in both sets.

    print("Set A:", set_a)
    print("Set B:", set_b)

    # Step 2: Perform union operation
    union_set = set_a.union(set_b)
    # The union() method combines both sets into one,
    # automatically removing duplicates.
    # Internally:
    # It will first take all elements from set_a: {1,2,3,4}
    # Then add unique elements from set_b: 5 and 6
    # So final = {1,2,3,4,5,6}

    print("Union of A and B:", union_set)


# Run the function
union_of_sets()

"""
📖 Paragraph Explanation (Big Picture):
1. We defined two sets: {1,2,3,4} and {3,4,5,6}.
2. The union() method was applied. This operation combines elements from both sets,
   but because sets don’t allow duplicates, repeated elements (like 3 and 4) appear only once.
3. The final result = {1,2,3,4,5,6}.
4. Key learning: union() is used when you want to merge sets without worrying about duplicate entries.
"""
