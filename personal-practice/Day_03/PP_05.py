# 23. Write a function that finds the maximum of three numbers.
def max_of_three(a, b, c):
    # Option 1: Use built-in max() function
    return max(a, b, c)
    
    # Option 2 (manual way):
    # if a >= b and a >= c:
    #     return a
    # elif b >= a and b >= c:
    #     return b
    # else:
    #     return c

# Testing
print(max_of_three(3, 7, 5))  # 7

"""
Summary:
We find the maximum among three numbers using Python’s built-in max() (or manual comparison).
"""
