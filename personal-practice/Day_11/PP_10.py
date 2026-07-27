# Create a script using the os module that lists all files in the current directory.
import os  # OS module helps with file system operations

# List all files in current directory
files = os.listdir(".")  
# "." means current directory.
# os.listdir returns list of file/folder names.

print("Files in current directory:", files)  
# Prints the list.

"""
📖 Paragraph Explanation:
1. os.listdir(".") scans current folder.
2. Returns list of all files/folders.
3. Key learning: OS module is essential for interacting with the file system.
"""
