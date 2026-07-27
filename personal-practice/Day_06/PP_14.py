# Convert two lists into a dictionary (keys & values).
def lists_to_dict():
    # Step 1: Create two lists
    keys = ["a", "b", "c"]
    values = [1, 2, 3]

    print("Keys list:", keys)
    print("Values list:", values)

    # Step 2: Convert to dictionary
    my_dict = dict(zip(keys, values))
    # zip() pairs elements: ("a",1), ("b",2), ("c",3)
    # dict() converts these pairs into key:value form.

    print("Converted dictionary:", my_dict)


# Run function
lists_to_dict()

"""
📖 Paragraph Explanation:
1. We had two lists: ["a","b","c"] and [1,2,3].
2. Using zip(), they were paired into tuples → ("a",1),("b",2),("c",3).
3. dict() converted these pairs into a dictionary → {"a":1,"b":2,"c":3}.
"""
