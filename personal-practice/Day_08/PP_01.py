# Import math and find square root of 144.
# Step 1: Import math module
import math
# 'math' is a built-in Python module containing mathematical functions.
# Why: We need sqrt() function to calculate square root.
# Effect: All functions in math module become accessible via math.function_name.

# Step 2: Define number
num = 144
print("Number to find square root:", num)

# Step 3: Use math.sqrt() to find square root
sqrt_result = math.sqrt(num)
# What: math.sqrt(num) returns the square root of 'num'.
# Why: Direct way to calculate square root without manual calculation.
# Effect: 'sqrt_result' stores the computed value.

print("Square root of", num, "is", sqrt_result)

"""
📖 Paragraph Explanation:
1. We first import the math module to access its mathematical functions.
2. math.sqrt() calculates the square root efficiently.
3. Variable 'sqrt_result' stores the output.
4. Key learning: Python modules provide ready-to-use functions, making coding faster and accurate.
"""
