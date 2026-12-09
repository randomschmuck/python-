t=int(input("Enter the temperature :"))
p=int(input("Enter the pressure :"))

if (t>80 and p>150):
    print("CRITICAL")
elif (80>t>60 and 150>p>100):
    print("WARNING")
else:
    print("NORMAL")
