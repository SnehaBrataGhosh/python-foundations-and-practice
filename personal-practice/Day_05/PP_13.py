# Find common elements between two lists.
def common_elements(list1, list2):
    """
    Problem:
    Find elements present in both lists.
    """
    common = []
    print(f"Start common=[]")

    for idx, n in enumerate(list1):
        if n in list2:
            common.append(n)
            print(f"{n} in both lists -> common={common}")
        else:
            print(f"{n} not in both lists")

    print(f"Common elements: {common}")
    return common

# Example
common_elements([1,2,3,4], [3,4,5,6])
