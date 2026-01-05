print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
#first choice = left or right
road = (input("Which door you wan to go? Left or Right"))
if road == "right" or road == "Right" or road == "RIGHT":
    print("Game Over")
elif road == "left" or road == "LEFT" or road == "Left":
    print ("You Moved to next level")
else:
    print ("Invalid Choice - Game Over")
    exit()
#second choice = Swim or Wait
river = (input("Do you want to swim the river? Swim or Wait"))
if river == "Swim" or river == "SWIM" or river == "swim":
    print("Game Over")
elif river == "Wait" or river == "wait" or river == "WAIT":
    print("You moved to next level")
else:
    print("Invalid Choice - Game Over")
    exit()
#second choice = Red or Blue or Yellow
door = (input("Which door you want to go? Red, Blue or Yellow"))
if door == "Red" or door == "RED" or door == "red" or door == "Blue" or door == "BLUE" or door == "blue":
    print("Game OVer")
elif door == "Yellow" or door == "YELLOW " or door == "yellow":
    print("You Win")
print ("Invalid Choice - Game Over")



