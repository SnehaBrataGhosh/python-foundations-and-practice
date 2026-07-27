# Write a program to copy contents from one file to another.

# Step 1: Open source file to read
with open("test.txt", "r") as src:
    content = src.read()  
    # Reads entire file into variable 'content'

# Step 2: Open destination file to write
with open("copy.txt", "w") as dest:
    dest.write(content)  
    # Writes the content into new file 'copy.txt'

print("File copied successfully!")

"""
📖 Paragraph Explanation:
1. Reading source and writing destination → simple way to copy files.
2. 'w' mode in destination ensures fresh file or overwrite if exists.
3. Useful for backups, logs, and file replication.
"""
