# Write a function to calculate the factorial of a number.
def factorial(n):
    """
    Problem:
    Factorial of a number n is the product of all positive integers from 1 to n.
    Example: 5! = 5*4*3*2*1 = 120
    """
    
    result = 1  # Initialize result as 1 because multiplying by 1 won't change value
    print(f"Start: n={n}, result={result}")
    
    for i in range(1, n+1):  # Loop from 1 to n inclusive
        print(f"Multiplying result={result} by i={i}")
        result *= i  # Multiply result by the current number i
        print(f"Updated result={result}")
    
    print(f"Final factorial of {n} is {result}")
    return result

# Example
factorial(5)

"""
Explanation:
1. Initialize result=1: Needed because multiplying by 1 keeps our product correct.
2. Loop i=1 to n: Each number from 1 to n contributes to factorial.
3. result *= i: Updates product with current number.
4. After loop, result holds n! (factorial).
Dry-run for n=5:
- i=1: result=1*1=1
- i=2: result=1*2=2
- i=3: result=2*3=6
- i=4: result=6*4=24
- i=5: result=24*5=120
Final result=120
"""
