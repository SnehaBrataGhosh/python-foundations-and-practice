# Function to check if a number is prime.
def is_prime(n):
    # Step 1: Handle edge cases
    if n <= 1:
        print(f"{n} is not prime")
        return False

    # Step 2: Check divisibility
    for i in range(2, n):
        if n % i == 0:
            print(f"{n} divisible by {i} → Not prime")
            return False

    # Step 3: If no divisors found
    print(f"{n} is prime")
    return True

# Example run
is_prime(13)
is_prime(15)

"""
📖 Paragraph Explanation:
1. Numbers <= 1 are not prime.
2. Loop checks if 'n' is divisible by any number from 2 to n-1.
3. If divisible → not prime; else → prime.
4. Key learning: Prime numbers have exactly two distinct positive divisors: 1 and itself.
"""
