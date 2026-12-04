
hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))

if (seconds<0 or seconds>60 or minutes<0 or minutes>60):
    print("Invalid input")

else:

    seconds = seconds + 1
    
    if seconds == 60:
        seconds = 0
        minutes = minutes + 1
    
    if minutes == 60:
        minutes = 0
        hours = hours + 1

    

    print("Next time:", hours, ":", minutes, ":", seconds)
