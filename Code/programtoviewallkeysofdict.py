my_dict = {}

N = int(input("Enter the number of key-value pairs to be added: "))

for i in range(1, N + 1):
    key = input(f"Enter key {i}: ")
    value = input(f"Enter value for '{key}': ")
    my_dict[key] = value

print("\nComplete Dictionary:", my_dict)

print("\nKeys in the dictionary are:")
for key in my_dict.keys():
    print(key)
