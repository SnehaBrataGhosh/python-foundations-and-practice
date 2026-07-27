# Function to calculate Fibonacci series using recursion.
def fibonacci(n):
    # Step 1: Base cases
    if n == 0:
        print("Base case: fibonacci(0) = 0")
        return 0
    elif n == 1:
        print("Base case: fibonacci(1) = 1")
        return 1

    # Step 2: Recursive case
    print(f"Computing fibonacci({n}): fibonacci({n-1}) + fibonacci({n-2})")
    result = fibonacci(n - 1) + fibonacci(n - 2)
    print(f"Returning fibonacci({n}) = {result}")
    return result

# Example run: Print first 6 Fibonacci numbers
for i in range(6):
    print(f"Fibonacci({i}) = {fibonacci(i)}")

"""
📖 Paragraph Explanation:
1. Fibonacci sequence: 0,1,1,2,3,5,... each number is sum of previous two.
2. Base cases: n=0 → 0, n=1 → 1.
3. Recursive case: fibonacci(n) = fibonacci(n-1) + fibonacci(n-2).
4. Dry-run for n=5: fibonacci(5) = fibonacci(4)+fibonacci(3) → ... → 5.
5. Key learning: Recursion can elegantly solve series where each term depends on previous terms.
"""
