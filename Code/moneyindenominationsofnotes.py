
amount = int(input("Enter the amount: "))

denominations = [500, 200, 100, 50, 20, 10, 5, 1]
total_notes = 0

for note in denominations:
    count = amount // note
    if count > 0:
        print("₹", note, ":", count, "notes")
        total_notes += count
        amount = amount % note

print("Minimum number of notes =", total_notes)
