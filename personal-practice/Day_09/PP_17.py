# Create a custom exception class NegativeNumberError and use it.
# Step 1: Define custom exception
class NegativeNumberError(Exception):
    pass

# Step 2: Function to check number
def check_positive(num):
    if num < 0:
        raise NegativeNumberError("Number cannot be negative!")
    else:
        print("Number is positive:", num)

check_positive(-5)

"""
📖 Paragraph Explanation:

1. Custom exceptions are user-defined subclasses of Exception.
2. Useful to provide clear, meaningful error messages in your domain.
"""
