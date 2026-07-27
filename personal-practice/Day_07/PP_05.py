# Function with default arguments.
def greet(name="Guest"):
    # Step 1: 'name' has default value 'Guest'
    # If no argument is passed, 'name' = "Guest"
    print(f"Hello, {name}!")

# Example runs
greet("Alice")  # Pass argument
greet()         # No argument → default used

"""
📖 Paragraph Explanation:
1. Default arguments allow a function to be called with or without parameters.
2. If argument is missing, Python uses the default value.
3. This avoids errors and allows flexible function calls.
"""
