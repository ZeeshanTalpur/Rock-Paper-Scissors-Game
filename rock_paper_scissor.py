import random
import time
import os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

user_score=0
computer_score=0

options = ["rock","paper","scissors"]

clear()
while True:
    print("\t\t\tRock Paper Scissors Game\t\t\tUser Score:",user_score,"\tComputer Score:",computer_score)
    user_input=input("Type Rock/Paper/Scissors or Q to quit: ").lower()

    if user_input == "q":
        break
    
    if user_input not in ["rock","paper","scissors"]:
        print("Invalid input!")
        continue

    computer_pick=options[random.randint(0,2)]
    print("Computer picked ",computer_pick,".")

    if user_input == "rock" and computer_pick == "scissors":
        print("You won! ")
        user_score +=1
        continue

    if user_input == "paper" and computer_pick == "rock":
        print("You won! ")
        user_score +=1
        continue

    if user_input == "scissos" and computer_pick == "paper":
        print("You won! ")
        user_score +=1
        continue

    if user_input == computer_pick:
        print("Draw! ")
        continue

    else:
        print("Computer wins this time! ")
        computer_score+=1
        continue

clear()
print("\t\t\tRock Paper Scissors Game\t\t\tUser Score:",user_score,"\tComputer Score:",computer_score)

if user_score>0 or computer_score>0:
    if user_score>computer_score:
        print("Congratulations! You won!")
    elif user_score<computer_score:
        print("You Lose! Better Luck Next Time.")
    else:
        print("Its a draw! Hard Luck! ")
print("Quitting...")
time.sleep(2)
print("Goodbye!")