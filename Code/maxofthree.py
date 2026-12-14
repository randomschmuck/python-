A=int(input("Enter your number A:"))
B=int(input("Enter the second number B:"))
C=int(input("Enter the third number C:"))

if(A>B and A>C):
    largest="A"
if(B>A and B>C):
    largest="B"
if(C>A and C>B):
    largest="C"

print(f"The maximum number between the three is {largest}")

