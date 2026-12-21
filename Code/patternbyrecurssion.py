def pattern(n):
    if (n==0):
        print("")
        return  # When the function reads return it stops there
    print (n*"*")
    pattern (n-1)
n=int(input("Enter a number"))
print(pattern(n))