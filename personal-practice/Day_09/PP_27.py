# Create a nested function and demonstrate variable scope.
# Step 1: Define outer function
def outer():
    x = 10
    print("Outer x before inner call:", x)

    # Step 2: Nested inner function
    def inner():
        print("Inner can access outer x:", x)

    inner()
    print("Outer x after inner call:", x)

outer()

"""
📖 Paragraph Explanation:

1. Inner function can access variables from enclosing scope.
2. Demonstrates lexical scoping in Python.
3. Key learning: Nested functions allow modularity and controlled access to outer variables.
"""
