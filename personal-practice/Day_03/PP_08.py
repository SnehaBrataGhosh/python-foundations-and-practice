# 26. Print a right-angled triangle with *.
def right_triangle():
    # Row count = 5
    for i in range(1, 6):      # Loop from 1 to 5
        print("* " * i)        # Print i stars in row i

right_triangle()

"""
Summary:
We print stars in increasing order row by row to form a right-angled triangle.
"""
