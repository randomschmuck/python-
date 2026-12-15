a = int(input("Enter the number of students in Class 1: "))
b = int(input("Enter the number of students in Class 2: "))
c = int(input("Enter the number of students in Class 3: "))

import math
d = math.ceil(a/2)
e = math.ceil(b/2)
f = math.ceil(c/2)

total = d+e+f

print(f"Minimum desks required  = {total}")

