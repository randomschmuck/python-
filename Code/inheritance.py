class Employee:
    company="ITC"
    language="Python"
    salary="1200000"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class Programmer(Employee):
    company="ITC Infotech"
    def show(self):
        print(f"The name is {self.name} adn the salary is {self.salary}")
    language="C++"
    salary="1500000"
    def show(self):
       print(f"The name is {self.name} adn the salary is {self.salary}")

    def showLanguage(self):
         print(f"The name is {self.name} and he is good with langugage : {self.salary}")

a=Employee()
b=Programmer()

print(a.company, b.company)
print(a.language, b.language)
print(a.salary, b.salary)
