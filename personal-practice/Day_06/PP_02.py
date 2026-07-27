# Write a program to find the index of a given element in a tuple.
def find_index_in_tuple():
    # Step 1: Create a tuple
    # Again, we define a tuple of numbers. This tuple has fixed elements.
    numbers = (5, 10, 15, 20, 25, 30)
    # Index mapping for reference:
    # numbers[0]=5, numbers[1]=10, numbers[2]=15, numbers[3]=20, numbers[4]=25, numbers[5]=30

    print("Tuple created:", numbers)

    # Step 2: Choose an element whose index we want to find
    element_to_find = 20
    # This is the number we will search for inside the tuple.
    # Here we picked 20, which (from our index mapping above) is at index=3.

    print("Element to find:", element_to_find)

    # Step 3: Use tuple's .index() method
    # Tuples have a built-in function index(x) → returns the index of the first occurrence of x.
    found_index = numbers.index(element_to_find)
    # Internally: Python will check each element of the tuple from left to right
    # until it finds 'element_to_find'.
    # For 20:
    # Check numbers[0]=5? No
    # Check numbers[1]=10? No
    # Check numbers[2]=15? No
    # Check numbers[3]=20? Yes → return 3

    print(f"Index of {element_to_find} is:", found_index)


# Run the function
find_index_in_tuple()

"""
📖 Paragraph Explanation (Big Picture):
1. We first created a tuple of numbers (5, 10, 15, 20, 25, 30).
2. We chose a target element (20) that we want to find inside the tuple.
3. The .index() method was used → it scans the tuple from the start and returns
   the index of the first matching element.
4. For our tuple, 20 is found at position 3 (remember: indexing starts from 0).
5. Key learning: .index() is the fastest way to locate an element's position in
   tuples or lists, and if the element does not exist, Python raises an error.
"""
     