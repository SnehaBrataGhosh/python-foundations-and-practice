# Demonstrate local vs global variables with the same name.
# Step 1: Define a global variable
x = 100
print("Global x before function call:", x)

# Step 2: Define function with local variable of same name
def local_vs_global():
    x = 50  # local variable
    print("Inside function, local x =", x)

local_vs_global()

print("Global x after function call:", x)

"""
📖 Paragraph Explanation:

1. Global variable x = 100 exists outside any function.
2. Inside function, local x = 50 shadows global x.
3. Changes to local x do not affect global x.
4. Key learning: Local variables take precedence inside functions; globals remain unchanged unless explicitly declared global.
"""
