
s = input("Enter a string: ")

result = ""

for i in range(len(s)):
    prime = True

    if i < 2:
        prime = True
    else:
        for j in range(2, i):
            if i % j == 0:
                prime = False
                break

    if not prime:
        result = result + s[i]

print("String after deletion:", result)
