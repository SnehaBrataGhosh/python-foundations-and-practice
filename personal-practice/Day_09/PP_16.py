# Write a program that raises a custom exception if age < 18.
age = 16

# Step 1: Check age and raise exception
if age < 18:
    raise Exception("Age must be at least 18!")

"""
📖 Paragraph Explanation:

1. raise Exception manually triggers an exception.
2. Useful to enforce custom rules or validations.
"""
