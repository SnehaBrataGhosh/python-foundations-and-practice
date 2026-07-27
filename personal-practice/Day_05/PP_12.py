# Remove duplicates from a list.
def remove_duplicates_list(nums):
    """
    Problem:
    Remove repeated elements and preserve order.
    """
    unique = []
    print(f"Start unique={unique}")

    for idx, n in enumerate(nums):
        if n not in unique:
            unique.append(n)
            print(f"Add {n} -> unique={unique}")
        else:
            print(f"Skip {n} -> already in unique")

    print(f"List after removing duplicates: {unique}")
    return unique

# Example
remove_duplicates_list([1,2,2,3,4,3,5])
