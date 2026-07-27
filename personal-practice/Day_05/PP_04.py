# Write a function to return Fibonacci series up to n terms.
def fibonacci(n):
    """
    Problem:
    Fibonacci series: each number is sum of previous two numbers.
    Example: 0,1,1,2,3,5,8,...
    """
    series = []
    a, b = 0, 1  # Initialize first two Fibonacci numbers
    print(f"Start: a={a}, b={b}, series={series}")

    for i in range(n):
        series.append(a)
        print(f"Step {i+1}: Append {a} to series -> {series}")
        a, b = b, a + b  # Update a,b to next Fibonacci numbers
        print(f"Next a={a}, b={b}")

    print(f"Final Fibonacci series up to {n} terms: {series}")
    return series

# Example
fibonacci(7)

"""
Dry-run:
- Step1: append 0 -> series=[0], update a=1,b=1
- Step2: append 1 -> series=[0,1], update a=1,b=2
- Step3: append 1 -> series=[0,1,1], update a=2,b=3
- Step4: append 2 -> series=[0,1,1,2], update a=3,b=5
- Step5: append 3 -> series=[0,1,1,2,3], update a=5,b=8
- Step6: append 5 -> series=[0,1,1,2,3,5], update a=8,b=13
- Step7: append 8 -> series=[0,1,1,2,3,5,8]
"""
