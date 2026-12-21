maths=int(input("Enter marks of maths"))
phy=int(input("Enter marks of physics"))
chem=int(input("Enter marks of chemistry"))

if (((maths+phy+chem)/300)*100>=40 and maths>33 and chem>33 and phy>33):
    print("pass")
else:
    print("fail")

