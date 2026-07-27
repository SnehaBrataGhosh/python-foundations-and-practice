# 120. Write a program using with open() to safely read a file without needing close().
# Step 1: Use with statement
with open("sample.txt", "r") as file:
    content = file.read()
    # What: file is automatically closed after this block
    print("File content:", content)

"""
📖 Paragraph Explanation:

1. with open() ensures file is properly closed even if error occurs.
2. Simplifies file handling and prevents forgetting file.close().
3. Key learning: Prefer with open() for safe and clean file operations.
"""
