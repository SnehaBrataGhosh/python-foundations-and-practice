# Write a lambda function to calculate the square of a number.
# Step 1: Define lambda function
square = lambda x: x**2
# What: Lambda defines an anonymous function: input x -> output x squared
# Why: Quick, inline function without a separate def
# Effect: square can be called like a normal function

# Step 2: Call lambda function
num = 7
result = square(num)
print(f"Square of {num} is {result}")

"""
📖 Paragraph Explanation:

1. Lambda functions are inline, concise functions for simple operations.
2. Here, it takes one input x and returns x squared.
3. Useful for functional programming, map, filter, or quick calculations.
"""
