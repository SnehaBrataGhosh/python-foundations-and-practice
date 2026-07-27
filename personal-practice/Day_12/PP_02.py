# Read and print the contents of test.txt.

# Step 1: Open file in read mode
f = open("test.txt", "r")  
# "r" → read mode. File must exist, otherwise Python raises FileNotFoundError.
# f is a file object we can use to read data.

# Step 2: Read full content into a variable
content = f.read()  
# f.read() reads the entire file as a single string.
# Here, content = "Python DevOps Roadmap"

# Step 3: Print the content
print("File contents:", content)  
# Shows the text to user → "File contents: Python DevOps Roadmap"

# Step 4: Close the file
f.close()  
# Free resources, close file properly.

"""
📖 Paragraph Explanation:
1. Opening in "r" mode allows us to read existing content safely.
2. f.read() loads the whole file into memory as string → convenient for small files.
3. Closing file after reading ensures no resource leaks.
4. Key learning: Read operation does not modify file.
"""
