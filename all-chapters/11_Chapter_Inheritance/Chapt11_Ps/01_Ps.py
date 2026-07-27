# Create a class (2-D vector) and use it to create another class representing a 3-D
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"{self.x}i + {self.y}j"

class Vector3D(Vector2D):
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z

    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"

v2 = Vector2D(3, 4)
v3 = Vector3D(3, 4, 5)
print(v2)
print(v3)

