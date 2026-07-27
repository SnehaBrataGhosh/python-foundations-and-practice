# 20. Write a function to return factorial of a number.
def factorial(n):
    # Factorial means multiplying a number with all smaller positive integers
    # Example: 5! = 5 × 4 × 3 × 2 × 1 = 120
    
    result = 1  # Start with 1 (since multiplying by 0 makes everything 0)
    
    # Loop from 1 to n
    for i in range(1, n + 1):
        result *= i  # Multiply result with current number i
        # Example for n=5:
        # Step 1: result = 1*1 = 1
        # Step 2: result = 1*2 = 2
        # Step 3: result = 2*3 = 6
        # Step 4: result = 6*4 = 24
        # Step 5: result = 24*5 = 120
    
    return result

# Testing
print(factorial(5))   # 120
print(factorial(0))   # 1 (by definition, 0! = 1)

"""
Summary:
We calculate factorial by looping from 1 to n and multiplying step by step.
"""
