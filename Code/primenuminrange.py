L = int(input("Enter L: "))
R = int(input("Enter R: "))

for num in range(L, R + 1):
  if num > 1:
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
      if num % i == 0:
        is_prime = False
        break
    if is_prime:
      print(num, end=" ")
