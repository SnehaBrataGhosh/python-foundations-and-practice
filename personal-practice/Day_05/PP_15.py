# Use list comprehension to create a list of squares of even numbers from 1–20.
def flatten_2level(nested):
    """
    Problem:
    Convert [[1,2],[3,4],[5,6]] -> [1,2,3,4,5,6]
    """
    flat = []
    print(f"Start flat={flat}")

    for i, sublist in enumerate(nested):
        for j, item in enumerate(sublist):
            flat.append(item)
            print(f"Append nested[{i}][{j}]={item} -> flat={flat}")

    print(f"Flattened list: {flat}")
    return flat

# Example
flatten_2level([[1,2],[3,4],[5,6]])
