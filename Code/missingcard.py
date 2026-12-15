n = int(input("Enter the value of N: "))

cards = list(map(int, input("Enter the remaining card numbers: ").split()))

total = n * (n + 1) // 2
missing = total - sum(cards)

print("Missing card number is:", missing)

