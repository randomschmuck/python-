# Read parking duration in hours
hours = float(input("Enter parking duration in hours: "))

if hours <= 0:
    print("Invalid duration! Parking hours must be greater than 0.")
elif hours <= 2:
    fee = hours*30
    print(f"Parking Fee: ₹{fee}")
elif 2 < hours <= 5:
    fee = 2*30 + (hours-2)*50
    print(f"Parking Fee: ₹{fee}")
elif 5< hours <= 10:
    fee = 2*30 + 2*50 + (hours-5)*100
    print(f"Parking Fee: ₹{fee}")
else:
    fee = 2*30 + 2*50 + 3*100 + (hours-10)*150
    print(f"Parking Fee: ₹{fee}")