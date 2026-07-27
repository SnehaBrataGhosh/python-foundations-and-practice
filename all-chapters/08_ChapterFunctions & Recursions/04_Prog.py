# Precaution for sum of digits
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

print("Sum of digits in 1234:", sum_digits(1234))  # Output: 10
