# Demonstrate the use of sys.argv to read command-line arguments.
# python PP_11.py hello world

import sys  # sys.argv stores command-line arguments

print("All arguments:", sys.argv)  
# sys.argv[0] = script name, sys.argv[1:] = user args
# For "python script.py hello world", output:
# ['script.py', 'hello', 'world']

"""
📖 Paragraph Explanation:
1. sys.argv is a list of command-line arguments.
2. sys.argv[0] = filename, sys.argv[1:], etc. = actual inputs.
3. Key learning: sys.argv makes scripts dynamic and configurable via command-line.
"""
