# Precursive function for the first n natural numbers

def sum_n(n):
    if n == 0:
        return 0
    return n + sum_n(n - 1)

print("Sum of first 5 natural numbers:", sum_n(5))
