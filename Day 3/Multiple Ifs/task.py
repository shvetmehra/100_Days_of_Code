print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0
if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Your ticket will be $5.")
    elif age <= 18:
        bill = 7
        print("Your ticket will be $7.")
    else:
        print("Your ticket will be $12.")
        bill = 12
    Wants_Photo = input("do you want photo. Press y for Yes or n for No ")
    if Wants_Photo == "y":
        bill += 3
    print(f"Your final Bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")
