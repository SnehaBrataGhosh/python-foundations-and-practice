# Write a function to find factorial using recursion.
def add_two_numbers(a, b):
    # Step 1: Receive two numbers as parameters
    # 'a' and 'b' are placeholders for any numbers we pass into the function.
    # They hold the values temporarily inside the function.
    print(f"Received numbers: a={a}, b={b}")

    # Step 2: Perform addition
    result = a + b
    # What: Adds the values of 'a' and 'b'.
    # Why: Addition is the operation we want to perform.
    # Effect: Stores the sum in the variable 'result'.
    print(f"Computed sum: {result}")

    # Step 3: Return the result
    return result
    # The function sends back 'result' so it can be used outside.

# Example run
sum_result = add_two_numbers(10, 25)
print("Sum returned by function:", sum_result)

"""
📖 Paragraph Explanation:
1. The function 'add_two_numbers' takes two inputs, a and b.
2. It computes the sum using the '+' operator and stores it in 'result'.
3. 'result' is returned, so we can capture it when calling the function.
4. Key learning: Functions can take inputs (parameters), do processing, and return outputs.
"""
