def prime(n):
    if n <= 1:
        return "Not Prime"
    
    for i in range(2, n):
        if n % i == 0:
            return "Not Prime"  # No need for break; return exits immediately
    else:
        return "Prime"

n = int(input("Enter a number : "))
if n < 0:
    print("Enter a positive number")
else:
    print(prime(n))
