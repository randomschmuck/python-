import math
class calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"The square of the number is : {(self.n)*(self.n)}")

    def cube(self):
        print(f"The cube of the number is : {(self.n)*(self.n)*(self.n)}")

    def squareroot(self):
        print(f"The cube root of the number is : {math.sqrt(self.n)}")

a=calculator(4)
a.square()
a.cube()
a.squareroot()