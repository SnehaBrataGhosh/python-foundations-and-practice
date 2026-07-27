# Write a function that swaps two numbers using return values.
# Step 1: Define the function
def swap_numbers(x, y):
    # What: Function accepts two numbers x and y
    # Why: We want to swap their values without modifying global variables
    # Effect: Inside function, x and y store original numbers

    print("Before swap inside function: x =", x, ", y =", y)

    # Step 2: Swap using tuple unpacking
    x, y = y, x
    # What: Python allows swapping variables in one line
    # Why: Simple and avoids using temporary variables
    # Effect: x now has value of y, y now has value of x

    print("After swap inside function: x =", x, ", y =", y)

    # Step 3: Return swapped values
    return x, y
    # What: Returns the swapped values to the caller
    # Effect: Caller can store the swapped numbers

# Step 4: Call the function
a = 10
b = 20
print("Original numbers: a =", a, ", b =", b)

a, b = swap_numbers(a, b)
print("Numbers after swap: a =", a, ", b =", b)

"""
📖 Paragraph Explanation:

1. The function swap_numbers(x, y) takes two inputs.
2. Inside, tuple unpacking x, y = y, x swaps the values in one line.
3. Returning the swapped values allows the caller to reassign them to variables.
4. Prints inside the function show internal swapping process.
5. Key learning: Python allows simple and readable swapping without temporary variables.
"""
