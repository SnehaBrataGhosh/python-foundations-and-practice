# 108. Import only the pi value from math and print it.
# Step 1: Import only pi
from math import pi
# Effect: Only pi constant is imported (no need for math.pi)

# Step 2: Print value of pi
print("Value of pi is:", pi)
# Dry-run: pi = 3.141592653589793

"""
📖 Paragraph Explanation:

1. from math import pi imports only the needed constant.
2. Reduces namespace clutter; we don’t need full math module.
3. Key learning: selective imports improve readability and memory usage.
"""
