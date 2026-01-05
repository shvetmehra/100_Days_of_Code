def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1-n2
def multiply(n1, n2):
    return n1*n2
def divide(n1, n2):
    return n1/n2

Calculator = {"+": add, "-": subtract, "*": multiply, "/": divide}
#Pick Operator
def calculator_project():
    print("Available Operator: ")
    for symbol in Calculator:
        print(symbol)


    First_Number = int(input("What is your First Number\n"))
    Continue_Calculating = True

    while Continue_Calculating:
        Mathematical_Operator = input(f"Pick the choice of your Mathematical Operator: ('+', '-', '*', '/')")
        Second_Number = int(input("What is your Second Number\n"))


        if Mathematical_Operator in Calculator:
            calculation_process = Calculator[Mathematical_Operator]
            result = calculation_process(First_Number, Second_Number)
            print(F"{First_Number} {Mathematical_Operator} {Second_Number} = {result}")
        else:
            print("You have provided invalid inputs")
            continue
    user_choice = input("Do you want to use Same Number. Type 'Yes' or 'No' \n").lower()
    if user_choice == "yes":
        First_Number = result
    else:
        Continue_Calculating = False
    print("Thanks for using Calculator")
calculator_project()










