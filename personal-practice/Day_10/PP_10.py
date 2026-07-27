# 115. Write a program to count the number of words in a file.
# Step 1: Open file in read mode
file = open("sample.txt", "r")

# Step 2: Read content
content = file.read()

# Step 3: Split content into words
words = content.split()
# split() without argument splits by whitespace
# Effect: words = ['Hello', 'Python', 'This', 'is', 'an', 'extra', 'line.']

# Step 4: Count words
word_count = len(words)

# Step 5: Close file
file.close()

print("Number of words in file:", word_count)

"""
📖 Paragraph Explanation:

1. split() divides string into words based on spaces/newlines.
2. len() counts total words.
3. Key learning: Reading and analyzing words from a file is essential for text processing.
"""
