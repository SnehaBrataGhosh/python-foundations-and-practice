# Write a function to find the GCD of two numbers.
def gcd(a, b):
    """
    Problem:
    GCD (Greatest Common Divisor) is the largest number that divides both a and b.
    We'll use Euclidean algorithm.
    """
    print(f"Start: a={a}, b={b}")
    while b != 0:
        print(f"Calculating: a={a}, b={b}, next step a,b=b,a%b -> a={b}, b={a % b}")
        a, b = b, a % b  # Replace a with b, b with remainder of a/b
    
    print(f"Final GCD is {a}")
    return a

# Example
gcd(48, 18)

"""
Explanation:
1. While b != 0: Continue until remainder is 0.
2. a, b = b, a%b: Euclidean algorithm step.
3. Once b=0, a holds GCD.
Dry-run for 48,18:
- Step1: a=48, b=18 -> next a=18, b=48%18=12
- Step2: a=18, b=12 -> next a=12, b=18%12=6
- Step3: a=12, b=6 -> next a=6, b=12%6=0
- Done: GCD=6
"""
