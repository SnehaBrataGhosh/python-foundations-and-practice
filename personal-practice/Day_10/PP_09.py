# 114. Write a program to count how many lines are in a file.
# Step 1: Open file in read mode
file = open("sample.txt", "r")

# Step 2: Read lines into a list
lines = file.readlines()
# readlines() reads all lines and returns a list
# Effect: lines = ["Hello Python\n", "This is an extra line."]

# Step 3: Count lines
line_count = len(lines)
# len(lines) gives number of items in list → number of lines

# Step 4: Close file
file.close()

print("Number of lines in file:", line_count)

"""
📖 Paragraph Explanation:

1. readlines() converts file content into a list of lines.
2. len() counts the list items → line count.
3. Key learning: Counting lines is common for parsing, statistics, or validation.
"""
                              