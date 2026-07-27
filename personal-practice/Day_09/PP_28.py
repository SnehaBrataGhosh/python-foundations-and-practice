# Write a program that handles ZeroDivisionError and ValueError in one block.
try:
    a = int("abc")  # may raise ValueError
    b = 10 / 0      # may raise ZeroDivisionError
except (ZeroDivisionError, ValueError) as e:
    print("Exception occurred:", e)

"""
📖 Paragraph Explanation:

1. Multiple exceptions can be caught in a single except using a tuple.
2. 'e' stores the exception object, allowing detailed inspection.
3. Key learning: Combine exception handling to simplify code and catch multiple error types.
"""
