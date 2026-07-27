# Write a program using lambda + filter() to get all prime numbers from a list.
# Step 1: Define helper function to check prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

# Step 2: Define list
numbers = [1,2,3,4,5,6,7,8,9,10]

# Step 3: Filter primes using lambda
primes = list(filter(lambda x: is_prime(x), numbers))
print("Prime numbers:", primes)

"""
📖 Paragraph Explanation:

1. is_prime() checks if a number is prime using division up to sqrt(n).
2. filter(lambda) keeps elements for which lambda returns True.
3. Key learning: Lambda + filter allows functional-style selection based on conditions.
"""
