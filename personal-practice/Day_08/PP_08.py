# Use sys.argv to accept command-line arguments and print them.
# Step 1: Import sys module
import sys
# 'sys' module provides access to variables used or maintained by Python interpreter.
# sys.argv stores command-line arguments passed to the script.

# Step 2: Print all command-line arguments
print("Command-line arguments received:", sys.argv)
# What: sys.argv is a list where:
# - sys.argv[0] = script name
# - sys.argv[1:] = arguments passed
# Why: To see which arguments were passed when running the script
# Effect: Prints the full list of arguments

# Step 3: Optional: Loop through arguments
for idx, arg in enumerate(sys.argv):
    print(f"Argument {idx}: {arg}")

"""
📖 Paragraph Explanation:
1. sys.argv allows a script to receive inputs from the command line.
2. sys.argv[0] is always the script name; the rest are the arguments.
3. Useful for automation or passing parameters without user input.
4. Key learning: sys module connects Python scripts with the operating system environment.
"""
