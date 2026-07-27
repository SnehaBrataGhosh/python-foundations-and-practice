'''
5. Write a class vector representing a vector of n dimensions. Overload the + and *
operator which calculates the sum and the dot(.) product of them.
'''
class Vector:
    def __init__(self, values):
        self.values = values

    def __add__(self, other):
        return Vector([a + b for a, b in zip(self.values, other.values)])

    def __mul__(self, other):
        return sum(a * b for a, b in zip(self.values, other.values))  # Dot product

    def __str__(self):
        return " + ".join(f"{v}{chr(105 + i)}" for i, v in enumerate(self.values))

v1 = Vector([7, 8, 10])
v2 = Vector([1, 2, 3])
print(v1 + v2)  # Vector sum
print(v1 * v2)  # Dot product
