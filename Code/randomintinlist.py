import random

numbers = []

# Generate 10 random numbers between 1 and 20
for _ in range(10):
    num = random.randint(1, 20)
    numbers.append(num)

print(numbers)