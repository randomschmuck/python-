num_list = []

N = int(input("Enter the number of elements to be added: "))

for i in range(1, N + 1):
  num = int(input(f"Enter number {i}: "))
  num_list.append(num)

# Assume the first element is the largest
largest = num_list[0]

# Compare each element to find the largest
for num in num_list:
  if num > largest:
    largest = num

print("\nYour list of numbers is:", num_list)
print("The largest number in the list is:", largest)
