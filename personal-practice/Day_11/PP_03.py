# Import only factorial from math and calculate 7!.
from math import factorial  # Import only the factorial function from math module.

# Calculate factorial of 7
result = factorial(7)  
# Internally: factorial(7) = 7 * 6 * 5 * 4 * 3 * 2 * 1 = 5040.

print("7! =", result)  
# The variable 'result' now contains 5040, which is printed.

"""
📖 Paragraph Explanation:
1. Instead of importing the whole math module, we imported only factorial.
2. factorial(7) multiplies numbers from 7 down to 1 → result is 5040.
3. print() shows the final answer.
4. Key learning: Selective import (from math import factorial) saves memory and improves readability.
"""
