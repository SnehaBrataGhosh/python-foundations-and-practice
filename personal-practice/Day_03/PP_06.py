# 24. Write a function that accepts *args and returns their sum.
def sum_args(*args):
    # *args means the function can take multiple inputs
    # Example: sum_args(1,2,3) → args = (1,2,3) (a tuple)
    
    total = 0
    for num in args:   # Loop through all numbers
        total += num   # Add them one by one
    return total

# Testing
print(sum_args(1, 2, 3, 4, 5))  # 15

"""
Summary:
We use *args to accept many inputs and loop through them to calculate the sum.
"""
