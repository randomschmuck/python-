class programmer:
    company="Microsoft"
    def _init_(self, name, salary, pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode

p= programmer("Harry", 5000000, 411046)
print(p.name ,p.salary ,p.company)
