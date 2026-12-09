class Employee:
    language="python" # this is class attribute
    salary="1200000"

harry= Employee
harry.name = "Harry"  # this is an instance attribute  
print(harry.name,harry.language,harry.salary)

rohan=Employee
harry.name="Rohan"
print(harry.name,harry.language,harry.salary)

# here name is an instance attribute and salary and language are class attributes as they directly belong to the class