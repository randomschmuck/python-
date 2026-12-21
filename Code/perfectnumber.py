a=int(input("Enter the number :"))
s=0

for i in range (1,a):
        if a%i==0:
          
          s= s+i**2

if s==a:
    print("Perfect Number")
else:
    print("Not a perfect Number")
