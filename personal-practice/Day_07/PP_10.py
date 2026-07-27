# Function to calculate GCD of two numbers.
def gcd(a, b):
    # Step 1: Use Euclidean algorithm
    while b != 0:
        print(f"Computing GCD: a={a}, b={b}")
        a, b = b, a % b
        print(f"Updated values: a={a}, b={b}")

    print(f"GCD is {a}")
    return a

# Example run
gcd(48, 18)

"""
📖 Paragraph Explanation:
1. GCD is the greatest number dividing both a and b.
2. Euclidean algorithm: replace (a,b) with (b, a%b) repeatedly until b=0.
3. The last non-zero a is the GCD.
4. Key learning: This is an efficient iterative method to find GCD.
"""
