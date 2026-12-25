set1 = set()
set2 = set()

# Input for first set
N1 = int(input("Enter the number of elements for Set 1: "))
for i in range(1, N1 + 1):
    item = input(f"Enter element {i} for Set 1: ")
    set1.add(item)

# Input for second set
N2 = int(input("\nEnter the number of elements for Set 2: "))
for i in range(1, N2 + 1):
    item = input(f"Enter element {i} for Set 2: ")
    set2.add(item)

print("\nOriginal Set 1:", set1)
print("Set 2:", set2)

# Remove items from set1 that are not common to both sets
set1.intersection_update(set2)

print("Updated Set 1 (common items only):", set1)
