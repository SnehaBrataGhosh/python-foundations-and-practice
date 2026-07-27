# Create a package with two modules and import them in a main script.
# Step 1: Create package folder 'mypackage'
# Inside 'mypackage', create __init__.py (can be empty)
# Then create two modules: mod1.py and mod2.py
"""
# mod1.py
def func1():
    print("Function 1 from mod1")

# mod2.py
def func2():
    print("Function 2 from mod2")
"""

# Step 2: Main script to import modules
from mypackage import mod1, mod2

# Step 3: Call functions
mod1.func1()
mod2.func2()

"""
📖 Paragraph Explanation:
1. Packages are folders with __init__.py containing modules.
2. Modules inside package can be imported and used.
3. Useful for structuring large projects and reusing code.
"""
