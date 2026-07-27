# Demonstrate try-except-finally with a file operation.

try:
    f = open("sample.txt", "r")  # Attempt to open file
    # f is a file object pointing to sample.txt
    content = f.read()           # Read full content into 'content'
    print("File content:", content)
except FileNotFoundError:
    # Handle error if file does not exist
    print("File not found error!")
finally:
    # Ensure cleanup
    try:
        f.close()  # Close file if it was opened successfully
    except NameError:
        # f doesn't exist if open() failed → ignore
        pass
    print("File operation attempt completed.")

"""
📖 Paragraph Explanation:
- try → risky operation (file may not exist)
- except FileNotFoundError → handles missing file gracefully
- finally → always executes to clean up resources
- Dry-run:
    1. sample.txt exists → prints content + completion message
    2. sample.txt missing → prints error + completion message
- Key learning: finally ensures cleanup even if exception occurs
"""
