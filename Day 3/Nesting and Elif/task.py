print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age?\n"))
    if age <= 12:
        print("Please pay $5 as Ticket Price")
    elif age <=18:
        print("Please pay $7 as Ticket Price")
    else:
        print("Please pay $12 as Ticket Price")
else:
    print("Sorry you have to grow taller before you can ride.")
