# 117. Write a program to read a file line by line and print each line.
# Step 1: Open file in read mode
file = open("sample.txt", "r")

# Step 2: Loop through each line
for line in file:
    print(line.strip())
    # strip() removes newline characters at end

# Step 3: Close file
file.close()

"""
📖 Paragraph Explanation:

1. Looping directly over file object reads line by line efficiently.
2. strip() cleans up trailing newlines.
3. Key learning: Reading line by line saves memory for large files.
"""
