class Employee:
    company="ITC"
    language="Python"
    salary="1200000"
    name="Default"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class Coder:
   language="Python"
   def printLanguages(self):
       print(f"Out of all the types of languages this is your language : {self.language}") 




class Programmer(Employee,Coder):

    def showLanguage(self):
         print(f"The name of company is {self.company}")

a=Employee()
b=Programmer()


b.show()
b.printLanguages()
b.showLanguage()