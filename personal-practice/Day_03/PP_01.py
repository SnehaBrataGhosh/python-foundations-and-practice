# 19. Write a function to check if a number is prime.
def is_prime(n):
    # First check: Prime numbers must be greater than 1
    if n <= 1:
        return False   # Numbers 0, 1, and negatives are NOT prime
    
    # Now we need to check if the number has any divisors
    # A divisor is a number that divides n exactly (without remainder)
    # We only need to check divisors up to sqrt(n), not till n
    # Example: For 36, sqrt(36)=6, factors appear in pairs (2x18, 3x12, 6x6)
    
    for i in range(2, int(n**0.5) + 1):  
        # If n is divisible by any i, it means it's not prime
        if n % i == 0:
            return False   # Found a divisor, so return False
    
    # If no divisors are found, it is prime
    return True

# Testing
print(is_prime(7))   # Expected True (prime)
print(is_prime(10))  # Expected False (not prime)

"""
Summary:
We check if a number is prime by testing divisibility from 2 up to sqrt(n).
If divisible by any number, it’s not prime; otherwise, it’s prime.
"""
