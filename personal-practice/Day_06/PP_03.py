# Convert a tuple into a list and back to a tuple.
def tuple_to_list_and_back():
    # Step 1: Create a tuple
    # A tuple is an immutable (unchangeable) sequence in Python.
    # We define it with parentheses.
    numbers = (1, 2, 3, 4, 5)
    # Index mapping:
    # numbers[0]=1, numbers[1]=2, numbers[2]=3, numbers[3]=4, numbers[4]=5

    print("Original tuple:", numbers)

    # Step 2: Convert tuple → list
    numbers_list = list(numbers)
    # The list() constructor takes any iterable (like a tuple) and converts it into a list.
    # Why: lists are mutable, so unlike tuples, we can add/remove/modify elements.

    print("Converted to list:", numbers_list)

    # Step 3: Convert list → tuple
    new_tuple = tuple(numbers_list)
    # The tuple() constructor takes any iterable and converts it back into a tuple.
    # Why: sometimes after modifications, we want to lock the data again (immutability).
    # Now new_tuple is again immutable.

    print("Converted back to tuple:", new_tuple)


# Run the function
tuple_to_list_and_back()

"""
📖 Paragraph Explanation (Big Picture):
1. We started with a tuple (1, 2, 3, 4, 5). Tuples are immutable, meaning their values cannot be changed directly.
2. Using list(tuple), we converted it into a list [1, 2, 3, 4, 5] because lists are mutable.
3. Once we have a list, we could (if needed) modify its elements.
4. Using tuple(list), we converted it back into a tuple, making the data immutable again.
5. Key learning: Converting between tuple and list allows us to switch between fixed (tuple) and flexible (list) data structures.
"""
