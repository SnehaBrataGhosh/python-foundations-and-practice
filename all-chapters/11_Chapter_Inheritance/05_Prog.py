# Class Method Example
class Employee:
    company = "Microsoft"

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

print(Employee.company)
Employee.change_company("Google")
print(Employee.company)
