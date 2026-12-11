list=[]

N=int(input("Enter the number of elements to be added"))


for i in range (1,N+1):
    item=(input(f"Enter the element to be added {i}:"))
    list.append(item)

print("Your updated list is", list)
