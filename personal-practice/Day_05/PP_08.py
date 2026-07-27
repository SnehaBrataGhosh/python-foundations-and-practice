# Write a function to sum all elements in a list.

def sum_list(nums):
    """
    Problem:
    Sum all elements by adding them one by one.
    """
    total = 0
    print(f"Start total={total}")

    for idx, n in enumerate(nums):
        total += n
        print(f"Add nums[{idx}]={n} -> total={total}")

    print(f"Sum of list {nums} is {total}")
    return total

# Example
sum_list([1,2,3,4,5])

"""
Dry-run:
- total=0+1=1
- total=1+2=3
- total=3+3=6
- total=6+4=10
- total=10+5=15
"""
