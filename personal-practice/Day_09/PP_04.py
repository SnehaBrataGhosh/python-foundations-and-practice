# Write a function that returns both the sum and product of two numbers.
# Step 1: Define the function
def sum_and_product(a, b):
    # What: Function takes two numbers a and b
    # Effect: Variables 'a' and 'b' store input numbers

    sum_val = a + b
    # What: Calculate sum
    # Effect: sum_val stores the sum of a and b

    prod_val = a * b
    # What: Calculate product
    # Effect: prod_val stores the multiplication of a and b

    return sum_val, prod_val
    # What: Returns two values as a tuple
    # Effect: Caller receives both results

# Step 2: Call the function
s, p = sum_and_product(5, 10)
print("Sum:", s, "Product:", p)

"""
📖 Paragraph Explanation:

1. Function calculates sum and product separately.
2. Returns both values using tuple unpacking.
3. Caller can store them in separate variables.
4. Key learning: Python functions can return multiple values efficiently.
"""
