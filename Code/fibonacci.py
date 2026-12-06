n = int(input("Enter how many terms (N): "))


a, b = 0, 1
count = 0

print("Fibonacci series:")
while count < n:
    print(a, end=" ")
    
    c = a + b
    a = b
    b = c
    count += 1
    