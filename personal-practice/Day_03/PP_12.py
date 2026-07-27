# 30. Print a diamond shape with *.
def diamond():
    rows = 5
    
    # Upper half of diamond
    for i in range(rows):
        print(" " * (rows - i - 1) + "* " * (i + 1))
    
    # Lower half of diamond (reverse order)
    for i in range(rows-2, -1, -1):
        print(" " * (rows - i - 1) + "* " * (i + 1))

diamond()

"""
Summary:
We combine a pyramid (upper part) and an inverted pyramid (lower part) to form a diamond shape.
"""
