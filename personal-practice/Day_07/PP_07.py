# Function using *args to sum all numbers.
def sum_numbers(*args):
    # Step 1: *args collects all arguments into a tuple
    print("Received numbers:", args)

    # Step 2: Initialize sum
    total = 0

    # Step 3: Loop through all numbers
    for num in args:
        total += num
        print(f"Adding {num} → total={total}")

    return total

# Example run
result = sum_numbers(5, 10, 15)
print("Sum of numbers:", result)

"""
📖 Paragraph Explanation:
1. *args allows passing any number of arguments to the function.
2. All arguments are packed into a tuple.
3. We loop through the tuple and calculate the total sum.
"""
