# this function shows the greatest number of 3
def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c

print("Greatest:", greatest(10, 25, 15))
