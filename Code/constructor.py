class Employee():
    language="Python"
    salary=1200000

    def __init__(self, name, salary, language): #Which is automatically called
      
        self.name=name
        self.language=language
        self.salary=salary
        print(" I am creating an object ")

    def getInfo(self):
        print(f"The language is {self.language} and the salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good Morning")

harry=Employee
harry.name=("Harry", 1300000, "Java Script")
print(harry.name , harry.salary, harry.language)

