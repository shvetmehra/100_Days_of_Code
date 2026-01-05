print("Welcome to the tip calculator!")
bill = float(input("what is total bill amount? $\n"))
people = float(input("How many guests are there? \n"))
tip = float(input("How much tip you wan to add? $10, $15, $20 \n"))
Bill_Per_Head = float(bill + tip)/people
print(f"Each Person Should Pay ${Bill_Per_Head}")
