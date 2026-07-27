# Write a program to list all files in the current directory using os.
# Step 1: Import os module
import os
# os module allows interaction with operating system, including file system.

# Step 2: List files in current directory
files = os.listdir('.')
# os.listdir(path) returns a list of all entries (files + folders) in 'path'.
# Here '.' means current directory.
# 'files' stores this list.

print("Files and folders in current directory:", files)

"""
📖 Paragraph Explanation:
1. os.listdir('.') lists everything in the current folder.
2. Useful to see available files or folders programmatically.
3. Key learning: os module allows Python to interact with the file system easily.
"""
