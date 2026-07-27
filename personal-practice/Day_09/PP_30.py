# Write a program that defines and raises your own exception OddNumberError if input is odd.
# Step 1: Define custom exception
class OddNumberError(Exception):
    pass

# Step 2: Function to check number
def check_even(num):
    if num % 2 != 0:
        raise OddNumberError("Input cannot be odd!")
    print("Number is even:", num)

check_even(5)  # triggers OddNumberError

"""
📖 Paragraph Explanation:

1. Custom exception OddNumberError signals domain-specific rule violation.
2. Function enforces even-number input.
3. Key learning: Custom exceptions enhance code readability and maintainability.
"""
