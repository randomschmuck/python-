def calc(n,m):
    add=n+m
    sub=n-m
    mul=n*m
    div=n/m
    return add,sub,mul,div

n=int(input("Enter a number :"))
m=int(input("Enter a number :"))

print(calc(n,m))