'''

6. Write __str__() method to print the vector as follows:
 7i + 8j +10k
Assume vector of dimension 3 for this problem.

'''
class Vector:
    def __init__(self, x, y, z):
        self.values = [x, y, z]

    def __str__(self):
        return f"{self.values[0]}i + {self.values[1]}j + {self.values[2]}k"

v = Vector(7, 8, 10)
print(v)
