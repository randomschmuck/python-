H=int(input("Enter the no of Hours: "))
M=int(input("Enter the no of Minutes: "))
S=int(input("Enter the no of Senconds: "))

angle=H*360+M*6+S*(1/10)

print(f"The angle made by minute hand: {angle}")