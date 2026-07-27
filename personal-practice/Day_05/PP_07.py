# Write a function to find the largest number in a list.
def largest_in_list(nums):
    """
    Problem:
    Find the largest number by comparing each element.
    """
    largest = nums[0]  # Start with first element
    print(f"Initial largest={largest}")

    for idx, n in enumerate(nums):
        print(f"Checking nums[{idx}]={n} vs largest={largest}")
        if n > largest:
            largest = n
            print(f"  Update largest={largest}")

    print(f"Largest number in list {nums} is {largest}")
    return largest

# Example
largest_in_list([10, 25, 7, 50, 30])

"""
Dry-run:
- Start largest=10
- 25>10 -> largest=25
- 7<25 -> no change
- 50>25 -> largest=50
- 30<50 -> no change
- Final largest=50
"""
