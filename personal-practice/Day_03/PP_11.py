# 29. Print an inverted pyramid with *.
def inverted_pyramid():
    rows = 5
    for i in range(rows, 0, -1):
        # Spaces increase, stars decrease
        print(" " * (rows - i) + "* " * i)

inverted_pyramid()

"""
Summary:
We print stars decreasing each row, with spaces at the start, making an inverted pyramid.
"""
