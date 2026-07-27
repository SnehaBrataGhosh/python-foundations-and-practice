# Count the number of words in a text file.

# Step 1: Open file safely
with open("test.txt", "r") as f:
    text = f.read()  
    # Reads all content into 'text' variable
    # text = "Python DevOps Roadmap\nConsistency is the key"

# Step 2: Split text into words
words = text.split()  
# split() separates string by whitespace → returns a list
# Dry-run: ["Python","DevOps","Roadmap","Consistency","is","the","key"]

# Step 3: Count number of words
count = len(words)  
# len() gives number of elements in list → here 7 words

# Step 4: Print result
print("Word count:", count)  

"""
📖 Paragraph Explanation:
1. f.read() → read content as string.
2. .split() → convert string to list of words using spaces.
3. len() counts elements in list → gives number of words.
4. Useful for text analysis, automated reports, etc.
"""
