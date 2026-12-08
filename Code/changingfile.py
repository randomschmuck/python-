word="Donkey"

with open("file.txt","r") as f:
    content=f.read()

new_content= content.replace("Donkey", "######")

with open("file.txt", "w") as f:
    content=f.write(new_content)


