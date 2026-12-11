year=int(input("Enter your year :"))

if(year%4==0):
    year="Leap"
else:
    year="Not Leap"

print(f"The year is a {year}")
