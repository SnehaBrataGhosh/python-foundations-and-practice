# 116. Write a program to copy the contents of one file into another.
# Step 1: Open source file in read mode
src = open("sample.txt", "r")

# Step 2: Open destination file in write mode
dest = open("copy.txt", "w")

# Step 3: Read content from source
content = src.read()

# Step 4: Write content to destination
dest.write(content)

# Step 5: Close both files
src.close()
dest.close()

print("File copied successfully.")

"""
📖 Paragraph Explanation:

1. Read source file completely.
2. Open destination file in write mode (creates or overwrites).
3. write() transfers content.
4. Key learning: File copying involves reading from one file and writing to another.
"""
