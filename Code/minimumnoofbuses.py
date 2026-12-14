a=int(input("Enter no of students in group 1:"))
b=int(input("Enter the no of students in group 2:"))
c=int(input("Enter the no of students in group 3:"))

buses1=(a+39)//40
buses2=(b+39)//40
buses3=(c+39)//40

total=buses1+buses2+buses3

print(f"THE NO OF BUSES NEEDED IS {total}")