my_list = []
unique_list = []

N = int(input("Enter the number of elements to be added: "))

for i in range(1, N + 1):
  item = input(f"Enter element {i}: ")
  my_list.append(item)

for item in my_list:
  if item not in unique_list:
    unique_list.append(item)

print("\nOriginal list:", my_list)
print("List after removing duplicates:", unique_list)
