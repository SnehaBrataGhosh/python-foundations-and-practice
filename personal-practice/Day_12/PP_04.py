# Use with open to read a file safely.

# Using 'with open' ensures file is closed automatically
with open("test.txt", "r") as f:  
    # f is a temporary file object scoped inside 'with' block
    data = f.read()  
    # Reads entire file content into 'data'
    print("File data:\n", data)  
    # Prints:
    # Python DevOps Roadmap
    # Consistency is the key
# At this point, file is automatically closed.

"""
📖 Paragraph Explanation:
1. 'with' automatically handles file closing → safer than manual close.
2. Reading inside 'with' block → variable 'data' stores file content.
3. Key learning: Using 'with open' prevents forgetting f.close(), reduces bugs.
"""
