import random

random_list = []

N = int(input("Enter the number of random elements to generate: "))

for i in range(1, N + 1):
  num = random.randint(1, 20)
  random_list.append(num)

print("\nGenerated list of random numbers (1 to 20):", random_list)
