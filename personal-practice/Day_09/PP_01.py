# Write a function that takes any number of arguments and returns their sum.
# Step 1: Define a function using *args to accept any number of arguments
def sum_all(*args):
    # What: *args allows the function to accept a variable number of positional arguments
    # Why: This makes the function flexible; it can sum 2 numbers or 20 numbers
    # Effect: Inside the function, 'args' is a tuple containing all passed arguments
    print("Arguments received (as tuple):", args)  # Visualize received arguments

    # Step 2: Initialize total sum variable
    total = 0
    # What: 'total' will store the cumulative sum
    # Why: Needed to accumulate sum during iteration
    # Effect: Starts from 0 and will increase as we add each element

    # Step 3: Iterate through all arguments
    for idx, num in enumerate(args):
        print(f"Step {idx+1}: Adding {num} to total {total}")
        total += num
        # What: Adds current number to total
        # Why: To accumulate the sum
        # Effect: total changes after each iteration

    # Step 4: Return the final sum
    return total
    # What: Returns the computed sum to the caller
    # Why: Needed so we can use or print the sum outside the function
    # Effect: Function ends and gives total as output

# Step 5: Call the function with multiple numbers
result = sum_all(5, 10, 15, 20)
print("Sum of all numbers is:", result)

"""
📖 Paragraph Explanation:

1. We defined sum_all(*args) to handle any number of numbers.
2. *args collects all inputs into a tuple so we can iterate over them.
3. We initialized a 'total' variable to 0 to accumulate the sum.
4. Using a for loop, we added each argument to 'total', printing intermediate steps to visualize flow.
5. Finally, we returned 'total' to get the sum.
6. Key learning: *args is powerful for creating flexible functions without limiting the number of inputs.
"""
    