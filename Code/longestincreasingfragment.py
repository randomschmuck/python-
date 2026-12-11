
longest = 0
current = 0
previous = None

while True:
    n = int(input("Enter a number (0 to stop): "))

    if n == 0:
        break

    if previous is None or n > previous:
        current += 1
    else:
        current = 1

    if current > longest:
        longest = current

    previous = n

print("Length of the longest increasing fragment:", longest)

