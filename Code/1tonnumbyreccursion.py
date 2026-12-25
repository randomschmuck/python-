n=int(input("Enter a number :"))

if (n<0):
    print("Enter a valid input")

def numbers(n):
    if n==0:
       return 0
    

    return n , numbers(n-1)
    
print(numbers(n))
