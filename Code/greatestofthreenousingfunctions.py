a=int(input("Enter a number :"))
b=int(input("Enter a number :"))
c=int(input("Enter a number :"))

def max (a,b,c):
    if (a>b and a>c):
        return a
    elif (b>a and b>c):
        return b
    else:
        return c

print(f"The greatest of the three number is ",(max(a,b,c)))
        
