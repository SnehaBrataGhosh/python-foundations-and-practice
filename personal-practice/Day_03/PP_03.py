# 21. Write a function that takes a string and returns it reversed.
def reverse_string(s):
    # Strings in Python support slicing
    # Syntax: string[start:end:step]
    # If step = -1, Python reads the string backwards
    
    return s[::-1]  # Reverse string using slicing

# Testing
print(reverse_string("hello"))   # "olleh"

"""
Summary:
We reverse the string using slicing with step -1, which reads characters from end to start.
"""
