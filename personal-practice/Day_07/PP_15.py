# Function to find power of a number using recursion.
def power(x, n):
    # Step 1: Base case
    if n == 0:
        print(f"Base case: {x}^{n} = 1")
        return 1

    # Step 2: Recursive case
    print(f"Computing {x}^{n}: {x} * power({x},{n-1})")
    result = x * power(x, n-1)
    print(f"{x}^{n} = {result}")
    return result

# Example run
res = power(2, 5)
print("Result:", res)

"""
📖 Paragraph Explanation:
1. Base case: any number^0 = 1.
2. Recursive case: multiply x by x^(n-1).
3. Dry-run: 2^5 → 2*2^4 → ... → 32.
4. Key learning: recursion simplifies repeated multiplication problems.
"""
