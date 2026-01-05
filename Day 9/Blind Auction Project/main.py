# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

from art import logo
print(logo)
print("Hello Bidder")

Bidder_Database = {}

while True:
    User_Name = input("What is your name?\n")
    User_Bid = int(input(User_Name + ", what is your bid ($)?\n"))
    Bidder_Database[User_Name] = User_Bid

    Further_User = input(User_Name + ", are there any other bidders? Type 'Yes' or 'No'\n").lower()

    if Further_User == 'no':
        break

def Highest_Bidder(Bidder_Database):
    Highest_Bid = 0
    winner = ""
    for bidder in Bidder_Database:
        bid_amount = Bidder_Database[bidder]
        if bid_amount > Highest_Bid:
            Highest_Bid = bid_amount
            winner = bidder
    print(f"The highest bidder for this auction is {winner} with a bid of ${Highest_Bid}.")

Highest_Bidder(Bidder_Database)
