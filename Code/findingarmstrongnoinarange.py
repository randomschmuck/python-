start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

print("Armstrong numbers are:")

for num in range(start, end + 1):
    temp = num
    digits = 0
    total = 0

    # Count the number of digits
    while temp > 0:
        digits += 1
        temp //= 10

    temp = num

    # Calculate the sum of digits raised to the power of digits
    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10

    if total == num:
        print(num)