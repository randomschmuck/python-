numbers=[]
i=0
for i in range (1,6):
    n=int(input(f"Enter the number {i} : "))
    numbers.append(n)
print(numbers)

def smallest(numbers):
    smallest=numbers[0]

    for num in numbers:
        if num<smallest:
            smallest=num
    return smallest

print(f"The smallest number of all is : {smallest(numbers)}")


