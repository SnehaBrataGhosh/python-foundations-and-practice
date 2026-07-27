# 112. Read the content of the file created above.
# Step 1: Open file in read mode
file = open("sample.txt", "r")
# "r" mode → read mode, file must exist

# Step 2: Read content
content = file.read()
# read() reads the entire file as a string
# Effect: content = "Hello Python"

# Step 3: Close file
file.close()

print("File content:", content)

"""
📖 Paragraph Explanation:

1. Open file in read mode to fetch stored content.
2. read() fetches entire content into a string.
3. Key learning: Reading files allows processing stored data in programs.
"""
