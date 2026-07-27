# Create a new file test.txt and write “Python DevOps Roadmap” into it.


# Step 1: Open a file in write mode
f = open("test.txt", "w")  
# open(filename, mode) opens a file. 
# "w" mode → write mode. 
# If file doesn't exist → it is created automatically.
# If file exists → all previous content is erased (overwritten).
# Here, 'f' is a file object that we can use to write data.

# Step 2: Write text to the file
f.write("Python DevOps Roadmap")  
# f.write() method writes the given string into the file.
# After this line, the file contains: "Python DevOps Roadmap"
# Internally, Python writes bytes to disk.

# Step 3: Close the file to save changes
f.close()  
# Closing the file ensures all buffered data is written to disk.
# If we don't close, data may remain in memory and not actually saved.

"""
📖 Paragraph Explanation:
1. We opened a file in write mode which either created or cleared the file.
2. Using f.write(), we placed the text inside the file.
3. f.close() flushes memory buffer → writes to disk and frees resources.
4. Key learning: Always close files after writing to prevent data loss.
"""
