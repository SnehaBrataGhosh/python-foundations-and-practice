# Use math to calculate factorial of a number.
# Step 1: Import math module
import math
# 'math' module contains factorial function among many other mathematical utilities.
# This makes our code simpler and avoids writing custom factorial code.

# Step 2: Define number
num = 5
print("Number to calculate factorial:", num)

# Step 3: Use math.factorial() to calculate factorial
fact_result = math.factorial(num)
# What: math.factorial(num) computes num! = num * (num-1) * ... * 1
# Why: Prebuilt function avoids manual loop or recursion.
# Effect: Stores result in 'fact_result'.

print(f"Factorial of {num} is {fact_result}")

"""
📖 Paragraph Explanation:
1. math.factorial() directly computes factorial of a non-negative integer.
2. We import math to use this built-in function instead of writing our own.
3. Variable 'fact_result' holds the final computed value.
4. Key learning: Using built-in functions reduces code complexity and errors.
"""
