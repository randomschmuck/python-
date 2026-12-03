weight=int(input("Enter your wieght in kgs :"))
hieght=float(input("Enter your hieght in metres :"))

if (weight<0 or hieght<0):
    print("Invalid Input")
else:
    BMI=weight/(hieght)**2
    print(f"BMI of your body is : {BMI}")