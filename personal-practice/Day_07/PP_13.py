# Recursive function to find sum of digits.
def sum_of_digits(n):
    if n == 0:
        return 0
    else:
        print(f"Adding last digit {n%10} + sum_of_digits({n//10})")
        return n % 10 + sum_of_digits(n // 10)

# Example run
total = sum_of_digits(1234)
print("Sum of digits:", total)

"""
📖 Paragraph Explanation:
1. Base case: if n=0 → sum=0.
2. Recursive case: add last digit (n%10) + sum of remaining digits (n//10).
3. Dry-run: 1234 → 4+3+2+1=10.
"""
