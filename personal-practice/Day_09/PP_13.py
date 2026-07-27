# Write a program with try-except to handle divide by zero.
# Step 1: Input two numbers
a, b = 10, 0
print("Attempting division:", a, "/", b)

# Step 2: Try-except block
try:
    result = a / b
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")

"""
📖 Paragraph Explanation:

1. Try block executes code that may raise exceptions.
2. Except block catches ZeroDivisionError and prevents crash.
3. Key learning: Always handle potential runtime errors gracefully.
"""
