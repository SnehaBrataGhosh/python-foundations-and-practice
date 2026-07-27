# Write a program using os to check if a file exists.
import os

# Step 1: Define file name
file_name = "example.txt"
print("Checking file:", file_name)

# Step 2: Check existence
if os.path.exists(file_name):
    print("File exists")
else:
    print("File does not exist")

"""
📖 Paragraph Explanation:
1. os.path.exists() returns True if path exists, False otherwise.
2. Useful to prevent errors before reading/writing/deleting files.
"""
                                        