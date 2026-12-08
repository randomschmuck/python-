f= open("file.txt")
print(f.read())
f.close()

# same can be written using with
with open("file.text") as f:
    print(f.read())

# you dont have to explicitly close this file