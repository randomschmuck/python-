import math
x1=int(input("Enter first point x coordinate"))
x2=int(input("Enter second point x coordinate"))
y1=int(input("Enter first point y coordinate"))
y2=int(input("Enter second point y coordinate"))

distance=math.sqrt((x1-x2)^2)+((y1-y2 )^2)

print(f"The distance between these points is : {distance}")