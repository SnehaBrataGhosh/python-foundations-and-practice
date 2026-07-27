# 118. Write a program that writes a list of strings to a file (use writelines).
# Step 1: List of strings
lines_to_write = ["Line 1\n", "Line 2\n", "Line 3\n"]

# Step 2: Open file in write mode
file = open("list_file.txt", "w")

# Step 3: Write all lines at once
file.writelines(lines_to_write)
# writelines() writes each string in list as-is
# Effect: Creates 3 lines in file

# Step 4: Close file
file.close()

print("List of strings written successfully.")

"""
📖 Paragraph Explanation:

1. writelines() is efficient to write multiple lines.
2. Each string must include newline if required.
3. Key learning: Batch writing avoids repeated write() calls.
"""
