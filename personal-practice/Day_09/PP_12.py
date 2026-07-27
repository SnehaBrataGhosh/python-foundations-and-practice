# Use nonlocal to modify a variable in nested functions.
# Step 1: Define outer function
def outer_function():
    count = 0  # outer variable

    # Step 2: Define nested inner function
    def inner_function():
        nonlocal count
        # What: nonlocal allows modifying outer function variable
        count += 1
        print("Inner function incremented count to:", count)

    inner_function()
    inner_function()
    print("Outer function count after inner calls:", count)

outer_function()

"""
📖 Paragraph Explanation:

1. Without nonlocal, inner function cannot modify outer variable.
2. nonlocal keyword allows access to variables in nearest enclosing scope.
3. Key learning: Useful for nested function state manipulation.
"""
