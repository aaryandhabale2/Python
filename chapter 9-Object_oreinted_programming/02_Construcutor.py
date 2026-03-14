class Employee :
    def __init__(self , salary, name, bond):
        self.salary = salary   # cerate an instance of attribute of name salary and assign it
        self.name = name
        self.bond = bond

    def get_salary(self):
        return self.salary

    def get_info(self):
        print(f"the name of the employee{self.name}, the salary of employee {self.salary},the bond of employee {self.bond}years")

e1 = Employee(50000,"Aaryan",4)
e1.get_info()        