# Write a program to read input and handle if user enters non-integer.
# Step 1: Try to read integer input from user
try:
    val = int(input("Enter an integer: "))
    # What: input() reads a string from user
    # int() converts string to integer
    # Why: We want only integer input
    # Effect: If user enters valid integer, val stores it

    print("You entered:", val)
    # What: Print the valid integer entered
    # Effect: Visual feedback to user

# Step 2: Handle invalid input
except ValueError:
    # What: Catches error if conversion fails
    # Why: User may enter letters or invalid number
    # Effect: Prevents program crash
    print("Error: Please enter a valid integer!")

"""
📖 Paragraph Explanation:

1. input() always returns a string; int() converts it.
2. If conversion fails, ValueError is raised.
3. try-except ensures program continues safely even with invalid input.
4. Key learning: Always validate user input to prevent runtime errors.
"""
