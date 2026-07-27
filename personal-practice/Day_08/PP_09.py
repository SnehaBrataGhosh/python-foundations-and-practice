# Create a custom module with a function greet(name) and import it.
# Step 1: Create a file named 'my_module.py' with this content:
"""
def greet(name):
    print(f'Hello, {name}!')
"""

# Step 2: Import the custom module
import my_module
# 'import my_module' makes all functions in my_module.py available.

# Step 3: Call the greet function
my_module.greet("Alice")
# What: Calls function greet in my_module
# Why: To demonstrate custom module usage
# Effect: Prints greeting to the console

"""
📖 Paragraph Explanation:
1. Python allows creating your own modules (files with .py extension).
2. Functions inside modules can be imported and used in other scripts.
3. Key learning: Modules organize code into reusable components.
"""
