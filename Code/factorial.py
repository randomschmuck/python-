n=int(input("Enter a number :"))
i=1
factorial=1
for i in range (1,n+1):
    factorial=factorial*i
    
print(f"The factorial of first {n} numbers is {factorial}")
i=i+1
