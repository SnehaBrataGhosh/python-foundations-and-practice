# @property, @getter, and @setter Example
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):  # Getter
        return self._name

    @name.setter
    def name(self, value):  # Setter
        if len(value) > 1:
            self._name = value
        else:
            print("Name too short!")

p = Person("Alice")
print(p.name)      # Getter
p.name = "Bob"     # Setter
print(p.name)
