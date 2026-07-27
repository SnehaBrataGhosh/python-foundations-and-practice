# 110. Create your own module mymodule.py with a function add(a,b) and use it in another file.
# main.py
import mymodule
# What: Imports custom module

result = mymodule.add(10, 20)
# What: Calls add() function from mymodule
# Effect: result = 30

print("Sum using custom module:", result)

"""
📖 Paragraph Explanation:

1. Custom modules allow code reuse across programs.
2. Defining functions in separate files improves modularity.
3. Key learning: Python modules are simple yet powerful for structuring large projects.
"""

