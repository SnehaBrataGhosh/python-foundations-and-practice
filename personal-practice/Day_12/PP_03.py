# Append “Consistency is the key” to the same file.

# Step 1: Open file in append mode
f = open("test.txt", "a")  
# "a" → append mode. Existing content is preserved.
# Any new write operations are added at the end of the file.

# Step 2: Write the new line
f.write("\nConsistency is the key")  
# "\n" → newline character to move to next line.
# Now file has:
# Python DevOps Roadmap
# Consistency is the key

# Step 3: Close the file
f.close()  
# Saves changes and frees resources.

"""
📖 Paragraph Explanation:
1. Append mode keeps old data intact and adds new data at the end.
2. f.write("\n...") moves cursor to new line → preserves formatting.
3. Closing file ensures all writes reach disk.
4. Key learning: Append mode is used for logs, incremental writes.
"""
