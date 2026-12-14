import math

g1 = int(input("Enter students in Group 1: "))
g2 = int(input("Enter students in Group 2: "))
g3 = int(input("Enter students in Group 3: "))

total_students = g1 + g2 + g3
buses = math.ceil(total_students / 40)

print("Minimum buses required:", buses)