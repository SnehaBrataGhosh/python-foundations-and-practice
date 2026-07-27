# Handle file not found error using exception handling.

# Step 1: Start try block to attempt file operations
try:
    with open("unknown.txt", "r") as f:
        content = f.read()  
        # If file exists, reads content into 'content'
        # Dry-run:
        # File exists → content = file text
        # File doesn't exist → triggers FileNotFoundError
except FileNotFoundError:  
    # Step 2: Handle exception if file does not exist
    print("Error: File not found!")  
    # Program continues without crashing

"""
📖 Paragraph Explanation:
- try block → attempts risky operation that may fail
- open("unknown.txt", "r") → could raise FileNotFoundError
- except FileNotFoundError catches the error → prevents program crash
- Dry-run scenario:
    1. File exists → prints content
    2. File missing → prints error message
- Key learning: Always handle file exceptions for robust programs.
"""
