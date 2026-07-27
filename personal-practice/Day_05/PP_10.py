# Write a function using *args to return the maximum number.
def max_args(*args):
    """
    Problem:
    Accept variable number of arguments and find the maximum.
    """
    if not args:
        print("No arguments provided -> return None")
        return None

    maximum = args[0]
    print(f"Start maximum={maximum}")

    for idx, n in enumerate(args):
        print(f"Check args[{idx}]={n} vs maximum={maximum}")
        if n > maximum:
            maximum = n
            print(f"  Update maximum={maximum}")

    print(f"Maximum of arguments {args} is {maximum}")
    return maximum

# Example
max_args(5, 10, 3, 20, 15)

"""
Dry-run:
- Start maximum=5
- 10>5 -> maximum=10
- 3<10 -> no change
- 20>10 -> maximum=20
- 15<20 -> no change
- Final maximum=20
"""
