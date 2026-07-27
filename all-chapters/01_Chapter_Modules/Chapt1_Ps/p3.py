# This programme spread all the files or folders or text files which are present in that particular directory using os module

import os

# Ask user for directory path
directory = input("Enter the directory path: ")

# Check if the directory exists
if os.path.exists(directory):
    contents = os.listdir(directory)
    print("Contents of the directory:")
    for item in contents:
        print(item)
else:
    print("Directory does not exist.")
