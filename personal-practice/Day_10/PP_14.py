# 119. Write a program to handle the error when a file is not found.
try:
    file = open("nonexistent.txt", "r")
    content = file.read()
    file.close()
except FileNotFoundError:
    print("Error: File not found!")

"""
📖 Paragraph Explanation:

1. Opening a missing file raises FileNotFoundError.
2. try-except ensures program doesn’t crash and gives meaningful message.
3. Key learning: Always handle missing files when reading in real-world applications.
"""
