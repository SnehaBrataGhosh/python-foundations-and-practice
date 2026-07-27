# Write a program that divides two numbers. Handle ZeroDivisionError.

# Step 1: Define a function to divide two numbers
def divide_numbers(a, b):
    # 'a' and 'b' are parameters that store input numbers for division
    try:
        result = a / b  
        # Python attempts division: a / b
        # If b=0 → triggers ZeroDivisionError
        # If b!=0 → stores the result in variable 'result'
        print("Division result:", result)  
        # Prints the division outcome to console
    except ZeroDivisionError:
        # Step 2: This block executes if division by zero occurs
        print("Error: Cannot divide by zero!")  
    finally:
        # Step 3: Always executed, useful for cleanup
        print("Division attempt completed.")

# Step 4: Call the function with safe and unsafe inputs
divide_numbers(10, 2)  # Safe division → prints 5.0
divide_numbers(10, 0)  # Unsafe division → triggers ZeroDivisionError

"""
📖 Paragraph Explanation:
- try → executes the risky operation (division)
- except ZeroDivisionError → catches divide-by-zero errors
- finally → runs always, ensures we know the attempt was made
- Dry-run:
    1. 10 / 2 → result = 5.0 → prints "Division result: 5.0" + "Division attempt completed."
    2. 10 / 0 → triggers ZeroDivisionError → prints error + "Division attempt completed."
- Key learning: Always handle possible exceptions to prevent crashes.
"""
