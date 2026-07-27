# Create a tuple and print the 3rd element.
def tuple_example():
    # Step 1: Create a tuple
    # A tuple is like a list, but immutable (cannot be changed once created).
    # Here we are creating a tuple with 5 numbers.
    numbers = (10, 20, 30, 40, 50)
    # What this does: assigns the entire collection of values (10,20,30,40,50)
    # into a variable named 'numbers'. The computer stores them in order with fixed positions (indexes).
    # Indexing starts at 0: numbers[0]=10, numbers[1]=20, numbers[2]=30, etc.

    print("Tuple created:", numbers)  # Display the tuple so we see what’s inside

    # Step 2: Access the 3rd element
    # Remember, Python uses 0-based indexing:
    # - 1st element is index 0
    # - 2nd element is index 1
    # - 3rd element is index 2
    third_element = numbers[2]
    # This line extracts the element at index=2 from 'numbers' tuple,
    # which is 30 in this case, and stores it in 'third_element'.
    # This does not modify the tuple, only reads from it.

    print("The 3rd element is:", third_element)  # Output the extracted element


# Run the function to see result
tuple_example()

"""
📖 Paragraph Explanation (Big Picture):
1. We created a tuple called 'numbers' with 5 elements. Tuples are immutable sequences.
2. Tuples are indexed starting from 0. So to access the 3rd element, we use index 2.
3. numbers[2] retrieves the value at position 3 (which is 30).
4. We stored it in a variable 'third_element' and then printed it.
5. The important part: Tuples preserve order like lists, but you cannot modify them after creation.
This teaches us how to create tuples, understand indexing, and retrieve specific elements.
"""
