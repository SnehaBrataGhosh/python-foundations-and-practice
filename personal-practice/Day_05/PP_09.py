# Write a recursive function to calculate the sum of digits of a number.
def sum_of_digits(n):
    """
    Problem:
    Sum digits of a number recursively.
    """
    print(f"sum_of_digits({n}) called")
    if n == 0:
        print("Base case reached -> return 0")
        return 0
    else:
        result = n % 10 + sum_of_digits(n // 10)
        print(f"Sum of digits for {n} -> {result}")
        return result

# Example
sum_of_digits(1234)

"""
Dry-run:
- sum_of_digits(1234) -> 4 + sum_of_digits(123)
- sum_of_digits(123) -> 3 + sum_of_digits(12)
- sum_of_digits(12) -> 2 + sum_of_digits(1)
- sum_of_digits(1) -> 1 + sum_of_digits(0)
- sum_of_digits(0) -> base case 0
- Total = 1+2+3+4=10
"""
    