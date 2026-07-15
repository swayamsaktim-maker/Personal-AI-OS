print("="*40)
print("Number Guessing Game")
print("="*40) 
import random
while True:
    computer = random.randint(1,100)
    attempt = 0

    while attempt<5:
        guess = int(input("guess a number between 1 and 100:" ))
        difference = abs(computer - guess)

        if guess == computer:
            print ("it is a correct guess")
            break

        elif difference <= 10:
            print("close")

        elif difference <= 5:
            print("very close")

        elif difference == 1:
            print("almost there")

        elif guess<computer:
            print("too low")

        else:
            print("too high")

        attempt += 1
        print("attempt used:",attempt)

    print("game is over")
    print("computer guess is:",computer)

    play_again = input("play again?(yes/no):").lower()
    if play_again == "yes":
        continue
    else:
        print("exit")
