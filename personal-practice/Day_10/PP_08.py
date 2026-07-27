# 113. Append "This is an extra line." to the same file.
# Step 1: Open file in append mode
file = open("sample.txt", "a")
# "a" mode → append, writes at end without erasing existing data

# Step 2: Write new line
file.write("\nThis is an extra line.")
# "\n" ensures new line before appending
# Effect: File now has two lines

# Step 3: Close file
file.close()

print("Content appended successfully.")

"""
📖 Paragraph Explanation:

1. Append mode preserves existing content.
2. Using "\n" for new line ensures proper formatting.
3. Key learning: Append mode is useful for logging or adding data incrementally.
"""
