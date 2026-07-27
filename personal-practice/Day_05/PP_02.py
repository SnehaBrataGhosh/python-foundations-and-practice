# Write a function to check if a number is prime.
def is_prime(n):
    """
    Problem:
    A prime number is greater than 1 and divisible only by 1 and itself.
    """
    if n <= 1:
        print(f"{n} is not prime because it's <= 1")
        return False
    
    for i in range(2, int(n**0.5)+1):  # Check divisibility up to sqrt(n)
        print(f"Checking if {n} is divisible by {i}")
        if n % i == 0:  # If divisible, not prime
            print(f"{n} is divisible by {i}, so it's not prime")
            return False
    
    print(f"{n} is prime")
    return True

# Example
is_prime(17)

"""
Explanation:
1. n<=1: Not prime by definition.
2. Loop 2 to sqrt(n): A number can't have factors greater than its square root.
3. n % i == 0: If divisible, n is not prime.
4. If no divisors found, n is prime.
Dry-run for n=17:
- Check i=2: 17%2!=0
- i=3: 17%3!=0
- i=4: 17%4!=0
No divisors found -> prime
"""
