# This program shows all the different kinds of functions

print("==== 1. Built-in Functions ====")
text = "Python"
print("Text:", text)
print("Length using len():", len(text))     # built-in function

print("\n==== 2. User-defined Function ====")
def welcome():
    print("Welcome to the world of Python!")

welcome()

print("\n==== 3. Function with Parameters ====")
def add(a, b):
    print("Addition:", a + b)

add(5, 3)

print("\n==== 4. Function with Return Value ====")
def square(x):
    return x * x

result = square(6)
print("Square of 6:", result)

print("\n==== 5. Function with Default Parameters ====")
def greet(name="Guest"):
    print("Hello,", name)

greet()
greet("Alice")

print("\n==== 6. Function with Keyword Arguments ====")
def student(name, age):
    print("Student Name:", name)
    print("Student Age:", age)

student(age=18, name="Ravi")

print("\n==== 7. Function with *args (Variable Arguments) ====")
def total_marks(*marks):
    print("All marks:", marks)
    print("Total:", sum(marks))

total_marks(70, 85, 90)

print("\n==== 8. Function with **kwargs (Keyword Arguments) ====")
def profile(**info):
    print("Profile Information:")
    for key, value in info.items():
        print(key, "→", value)

profile(name="Sita", city="Delhi", age=20)

print("\n==== 9. Lambda (Anonymous Function) ====")
cube = lambda x: x**3
print("Cube of 3 using lambda:", cube(3))
