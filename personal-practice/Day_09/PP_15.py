# Use finally block to always print “Execution Completed.”
a, b = 10, 0

try:
    result = a / b
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("Execution Completed.")

"""
📖 Paragraph Explanation:

1. finally block always executes, regardless of exception.
2. Useful for cleanup or guaranteed statements.
"""
