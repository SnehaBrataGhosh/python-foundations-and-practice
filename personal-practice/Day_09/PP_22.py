# Write a function that accepts numbers and raises an exception if negative.
# Step 1: Define function
def check_number(num):
    # What: num is input number
    # Why: We want to validate input
    if num < 0:
        # What: Checks if number is negative
        raise ValueError("Negative number not allowed!")
        # Effect: Stops function and raises error
    print("Number is valid:", num)
    # Effect: Only prints if number is non-negative

# Step 2: Call function
check_number(-10)

"""
📖 Paragraph Explanation:

1. raise ValueError manually triggers an exception for invalid input.
2. Useful for input validation or enforcing rules in functions.
3. Key learning: Always validate function parameters and provide clear errors.
"""
