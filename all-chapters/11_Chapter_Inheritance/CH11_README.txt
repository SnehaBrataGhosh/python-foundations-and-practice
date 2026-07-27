Chapter 11 – Inheritance and Advanced OOP

Overview
This folder contains programs that build on OOP by practicing inheritance and a few advanced class features. It includes examples of single, multilevel, and multiple inheritance, plus practical exercises using super(), class methods, properties, and operator overloading.

Concepts Covered
- Single-level, multilevel, and multiple inheritance
- Using super() to call a parent constructor
- @classmethod to modify class-level state
- @property with a setter (getter/setter pattern)
- Operator overloading (__add__, __mul__)
- Special methods like __str__ and __len__

Code Highlights
- Basic inheritance examples that show method access across parent/child classes
- A combined “good program” demonstrating:
  - super() in a child class constructor
  - classmethod to change a shared company field
  - property + setter validation for a name field
  - operator overloading for a custom Number class
- Practice exercises (problem set style):
  - Vector2D → Vector3D inheritance with custom __str__()
  - Animals → Pets → Dog inheritance with a bark() method
  - Employee salaryAfterIncrement property that updates increment via a setter
  - Complex number class with + and * operator overloading
  - N-dimensional vector class with vector addition and dot product
  - __str__ formatting for a 3D vector
  - __len__ returning the vector dimension

Learning Outcome
I learned how inheritance helps reuse and extend behavior, and how Python’s “dunder methods” make custom classes behave more like built-in types. The property and operator overloading exercises made class design feel more practical.

Notes
- The vector exercises include a couple of different Vector class implementations (3D formatting vs n-dimensional lists) because they were written for separate practice problems.
