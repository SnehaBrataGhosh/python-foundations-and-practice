# Import the math module and print the square root of 256.
import math  # Import the math module to access mathematical functions like sqrt, factorial, etc.

# Use sqrt() from the math module to find the square root of 256
result = math.sqrt(256)  
# Internally: sqrt(256) → finds a number x such that x*x = 256.
# Since 16 * 16 = 256, the result will be 16.0 (always float).

print("Square root of 256 is:", result)  # Prints the final result
# At this point, 'result' variable contains 16.0
# Printing makes the output visible to the user.

"""
📖 Paragraph Explanation:
1. We imported the math module, which gives access to advanced mathematical operations.
2. We called math.sqrt(256), which computed the square root of 256.
3. The answer is 16.0 because 16 squared = 256.
4. The print statement displayed the result to the user.
5. Key learning: Always use math.sqrt() when you want precise square root calculations.
"""
