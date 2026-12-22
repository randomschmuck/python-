numbers=[1,4,5,2,5,10,53,67,60,70,92]
new_list=[]
def even_list(numbers):
    for num in numbers:
        if num%2==0:
            new_list.append(num)
    return new_list

print(even_list(numbers))
