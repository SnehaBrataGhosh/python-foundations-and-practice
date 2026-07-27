# Use os to delete a file.
import os

# Step 1: Define file name
file_name = "test_file.txt"
print("File to delete:", file_name)

# Step 2: Delete file if it exists
if os.path.exists(file_name):
    os.remove(file_name)
    # os.remove(name) deletes the specified file
    print("File deleted successfully")
else:
    print("File does not exist")

"""
📖 Paragraph Explanation:
1. os.remove() deletes a file from the filesystem.
2. Always check if file exists using os.path.exists() to avoid errors.
3. Key learning: os module provides tools to manipulate files and directories programmatically.
"""
