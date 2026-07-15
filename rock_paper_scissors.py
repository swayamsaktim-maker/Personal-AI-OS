print("="*40)
print("Rock,Paper,Scissors Game")
print("="*40)
print("-"*40)
print("Computer VS User")
print("-"*40)

import random

while True:
    computer_score = 0
    user_score = 0

    choices = ["rock","paper","scissors"]
    attempt = 1
    while attempt < 6:
        computer = random.choice(choices)
        print("Round",attempt,"of 5")

        user = input("choose rock , paper or scissors:").lower()
        if computer == "rock" and user == "rock":
            print("draw")

        elif computer == "rock" and user == "paper":
            print("user win")
            user_score +=1

        elif computer == "rock" and user == "scissors":
            print("computer win")
            computer_score +=1

        elif computer == "paper" and user == "paper":
            print("draw")

        elif computer == "paper" and user == "rock":
            print("computer win")
            computer_score +=1

        elif computer == "paper" and user == "scissors":
            print("user win")
            user_score +=1

        elif computer == "scissors" and user == "paper":
            print("computer win")
            computer_score +=1

        elif computer == "scissors" and user == "rock":
            print("user win")
            user_score +=1

        elif computer == "scissors" and user == "scissors":
            print("draw")

        else:
            print("invalid,chose rock , paper or scissors")

        print("computer chose:",computer)

        attempt +=1
    print("-"*40)
    print(f"{'computer-score':<15}{'|'}{'user-score':>13}")
    print("-"*40)
    print(f"{computer_score:<15}{user_score:>13}")
    print("-"*40)

    if computer_score>user_score:
        print("final winner is computer")
    elif computer_score<user_score:
        print("final winner is user")
    else:
        print("match draw")

    again = input("play again?(yes/no):").lower()
    if again == "yes":
        continue
    else:
        break

