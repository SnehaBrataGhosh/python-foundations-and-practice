#Multiple Inheritance
class Father:
    def skill(self):
        print("I can drive.")

class Mother:
    def talent(self):
        print("I can cook.")

class Child(Father, Mother):
    pass

obj = Child()
obj.skill()
obj.talent()
