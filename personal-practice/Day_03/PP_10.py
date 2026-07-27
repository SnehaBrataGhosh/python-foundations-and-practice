# 28. Print a pyramid with *.
def pyramid():
    rows = 5
    for i in range(rows):
        # First print spaces (for alignment)
        print(" " * (rows - i - 1) + "* " * (i + 1))

pyramid()

"""
Summary:
We add spaces before stars so that they align in the shape of a pyramid.
"""
