# Create a class ‘Pets’ from a class ‘Animals’ and further create a class ‘Dog’ from ‘Pets’. Add a method ‘bark’ to class ‘Dog’.
class Animals:
    def speak(self):
        print("Animals can make sounds.")

class Pets(Animals):
    def pet_info(self):
        print("Pets are domesticated animals.")

class Dog(Pets):
    def bark(self):
        print("Woof! Woof!")

dog = Dog()
dog.speak()
dog.pet_info()
dog.bark()
