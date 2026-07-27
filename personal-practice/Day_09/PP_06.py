# Use *args to write a function that returns the maximum number.
# Step 1: Define function with *args to accept multiple numbers
def max_of_numbers(*args):
    # What: *args collects all positional arguments into a tuple
    # Why: Function can handle any number of inputs
    # Effect: args is a tuple containing all numbers

    print("Numbers received:", args)

    # Step 2: Initialize maximum variable
    max_num = float('-inf')  # Start with very small number
    # What: We start comparison with -infinity to ensure any number is larger
    # Effect: max_num will store the largest number found

    # Step 3: Iterate through numbers to find maximum
    for idx, num in enumerate(args):
        print(f"Checking number {num}, current max {max_num}")
        if num > max_num:
            max_num = num
            print(f"Updated max to {max_num}")

    # Step 4: Return the maximum
    return max_num

# Step 5: Call the function
result = max_of_numbers(10, 25, 5, 99, 42)
print("Maximum number is:", result)

"""
📖 Paragraph Explanation:

1. *args allows passing any number of arguments to a function.
2. We initialize max_num to -infinity so the first number is guaranteed to be larger.
3. Iterating over all numbers, we update max_num whenever a larger number is found.
4. Returning max_num gives the largest number among all inputs.
5. Key learning: *args + iteration allows flexible maximum number calculation for any count of inputs.
"""
