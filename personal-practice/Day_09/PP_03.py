# Create a function with default argument values.
# Step 1: Define a function with default values
def greet(name="Guest", message="Welcome"):
    # What: 'name' and 'message' have default values
    # Why: Defaults allow function to be called without arguments
    # Effect: If user passes no values, defaults are used

    print(f"{message}, {name}!")
    # What: Prints a greeting using the passed or default values
    # Effect: Outputs a personalized or default greeting

# Step 2: Call function without arguments
greet()
# Output: "Welcome, Guest!"

# Step 3: Call function with arguments
greet("Alice", "Hello")
# Output: "Hello, Alice!"

"""
📖 Paragraph Explanation:

1. Default arguments allow flexibility — function can work with or without user input.
2. If no value is passed, Python uses the default.
3. Key learning: Use defaults to simplify function calls and handle optional data.
"""
