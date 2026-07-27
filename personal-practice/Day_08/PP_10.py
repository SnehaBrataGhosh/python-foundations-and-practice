# Write a program to use from math import pi and calculate area of a circle.
# Step 1: Import only pi from math module
from math import pi
# Why: We only need 'pi', no need to import the full module.

# Step 2: Define radius
radius = 7
print("Radius of circle:", radius)

# Step 3: Calculate area
area = pi * radius ** 2
# What: π * r^2
# Effect: Stores circle area in 'area' variable

print(f"Area of circle with radius {radius} is {area}")

"""
📖 Paragraph Explanation:
1. from math import pi allows direct use of pi without math.pi
2. Area formula = πr^2
3. Key learning: selective imports reduce typing and improve readability.
"""
