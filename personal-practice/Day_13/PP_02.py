# Raise a custom exception NegativeNumberError if a number is negative.

# Step 1: Define custom exception
class NegativeNumberError(Exception):
    # Inherits from Python's built-in Exception
    pass  # No extra functionality needed, just a new exception type

# Step 2: Function to check number positivity
def check_positive(num):
    # 'num' stores the number to be checked
    if num < 0:
        # Step 3: Raise custom exception if number is negative
        raise NegativeNumberError(f"Negative number detected: {num}")
    else:
        print(f"Number is positive: {num}")

# Step 4: Use try-except to catch custom exception
try:
    check_positive(5)    # Positive → prints normal message
    check_positive(-3)   # Negative → raises NegativeNumberError
except NegativeNumberError as e:
    # Step 5: Catch the exception and store it in variable 'e'
    print("Custom Exception Caught:", e)

"""
📖 Paragraph Explanation:
- Custom exception class allows precise error handling
- raise triggers the exception manually if condition is met
- except catches the exception → prevents crash
- Dry-run:
    1. check_positive(5) → prints "Number is positive: 5"
    2. check_positive(-3) → raises NegativeNumberError → prints custom message
- Key learning: Custom exceptions improve readability and maintainability
"""
