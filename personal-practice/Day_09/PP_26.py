# Write a program using lambda + reduce() to calculate factorial.
from functools import reduce

# Step 1: Define number
n = 5

# Step 2: Use reduce with lambda
factorial = reduce(lambda x, y: x*y, range(1, n+1))
# What: multiply cumulatively all numbers from 1 to n
# Effect: factorial stores result

print(f"Factorial of {n} is:", factorial)

"""
📖 Paragraph Explanation:

1. reduce() applies a function cumulatively to items of a sequence.
2. Lambda multiplies numbers step by step.
3. Key learning: Functional approach to factorial using reduce and lambda.
"""
