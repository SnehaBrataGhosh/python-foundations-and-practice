# 111. Write a program to create a file and write "Hello Python" in it.
# Step 1: Open file in write mode
file = open("sample.txt", "w")
# What: open(filename, mode) opens a file
# "w" mode → write mode, creates file if it doesn't exist, truncates if it exists
# Effect: file object returned, assigned to 'file'

# Step 2: Write content
file.write("Hello Python")
# What: write() writes string into the file
# Effect: "Hello Python" is saved inside sample.txt

# Step 3: Close the file
file.close()
# Why: Close ensures data is flushed to disk and file is released

print("File created and content written successfully.")

"""
📖 Paragraph Explanation:

1. open() creates or opens a file for writing.
2. write() sends data to file, not console.
3. Always close files to avoid data loss.
4. Key learning: Basic file creation and writing is fundamental to file handling in Python.
"""
