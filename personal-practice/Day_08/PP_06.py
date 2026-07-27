# Use os to create a new folder.
import os

# Step 1: Define folder name
folder_name = "NewFolder"
print("Folder to create:", folder_name)

# Step 2: Create folder
if not os.path.exists(folder_name):
    # Check if folder already exists
    os.mkdir(folder_name)
    # os.mkdir(name) creates a new directory
    print("Folder created successfully")
else:
    print("Folder already exists")

"""
📖 Paragraph Explanation:
1. os.mkdir() creates a new directory.
2. os.path.exists() checks if folder already exists to avoid errors.
3. Key learning: Always check existence before creating files/folders to prevent exceptions.
"""
