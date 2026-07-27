# 27. Print an inverted right-angled triangle with *.
def inverted_triangle():
    for i in range(5, 0, -1):   # Loop backward from 5 down to 1
        print("* " * i)         # Print decreasing stars

inverted_triangle()

"""
Summary:
We print stars in decreasing order row by row to form an inverted triangle.
"""
