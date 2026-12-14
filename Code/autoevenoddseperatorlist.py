list=[]
even_list=[]
odd_list=[]

N = int(input("Enter the number of elements to be added :"))


for i in range (1,N+1):
    num=int(input(f"Enter the number to be added {i} : "))
    list.append(num)
print(f"Your list : {list}")

for num in list:
    if num%2==0:
        even_list.append(num)
    else:
        odd_list.append(num)

print(f"The list of even numbers : {even_list}")
print(f"The list of odd numbers : {odd_list}")
