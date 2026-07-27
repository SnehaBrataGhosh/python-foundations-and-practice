# Recursion with Fibonacci series
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci at position 6:", fibonacci(6))  # Output: 8
