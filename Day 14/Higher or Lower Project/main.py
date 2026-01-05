import random
from game_data import data
# Display art
from art import logo, vs
print (logo)
score = 0
game_should_continue = True
account_b = random.choice(data)

def format_data(account):
    """format the account data"""
    account_name = account["name"]
    account_descr = account["description"]
    account_country = account["country"]
    print(f"{account_name}, {account_descr}, {account_country}")

def check_answer(user_guess, a_follower, b_follower):
    """Take a user's guess and return if it is right"""
    if a_follower > b_follower:
        return user_guess == 'a'
    else:
        return  user_guess == 'b'


while game_should_continue:
    #generate a random account from game data
    account_a = account_b
    account_b = random.choice(data)
    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format_data(account_a)}")
    print(vs)
    print(f"Compare B: {format_data(account_b)}")

    #ask the user the guess
    guess = input("who has more follower? Type 'A or 'B': ").lower()

    #Clear the screen
    print("\n" * 20)
    print(logo)

    #check if user is correct

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]
    is_correct = check_answer(guess, a_follower_count, b_follower_count)

    #give feedback:
    if is_correct:
        score += 1
        print(f"you are right! Current Score{score}")
    else:
        print(f"you are wrong. Final Score {score}")
        game_should_continue = False


