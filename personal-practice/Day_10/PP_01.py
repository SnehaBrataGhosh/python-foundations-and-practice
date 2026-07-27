# 106. Import the math module and print the square root of 144.
# Step 1: Import math module
import math
# What: Loads the math module which contains mathematical functions
# Why: To use sqrt() function
# Effect: All math functions become accessible with math.<function_name>

# Step 2: Calculate square root
sqrt_value = math.sqrt(144)
# What: math.sqrt(n) calculates square root
# Effect: sqrt_value stores 12.0
# Dry-run: sqrt(144) → 12.0

# Step 3: Print result
print("Square root of 144 is:", sqrt_value)

"""
📖 Paragraph Explanation:

1. import math allows access to a large set of mathematical functions.
2. sqrt() is a standard function to calculate the square root.
3. Key learning: Using modules avoids rewriting common functions and organizes code.
"""
