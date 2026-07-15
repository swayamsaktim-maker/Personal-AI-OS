print("="*40)
print("Welcome to Quiz Game")
print("="*40)
quiz = []
Q = {
    "question": "what is the capital of India?",
    "A":"mumbai",
    "B":"new delhi",
    "C":"kolkata",
    "D":"chennai",
}
Q["ans"] = "B"
quiz.append(Q)

Q = {
    "question": "What is the national animal of India?",
    "A":"lion",
    "B":"elephant",
    "C":"tiger",
    "D":"leopard",
}
Q["ans"] = "C"
quiz.append(Q)

Q = {
    "question": "Which is the largest planet in our Solar System?",
    "A":"earth",
    "B":"mass",
    "C":"jupiter",
    "D":"saturn",
}
Q["ans"] = "C"
quiz.append(Q)

Q = {
    "question": "Who is known as the Father of the Nation in India?",
    "A":"Bhagat singh",
    "B":"Mahatma gandhi",
    "C":"Jawaharlal nehru",
    "D":"Sardar patel",
}
Q["ans"] = "B"
quiz.append(Q)

Q = {
    "question": "How many continents are there on Earth?",
    "A":"5",
    "B":"6",
    "C":"7",
    "D":"8",
}
Q["ans"] = "C"
quiz.append(Q)

Q = {
    "question": "Which is the fastest land animal?",
    "A":"lion",
    "B":"tiger",
    "C":"cheetah",
    "D":"leopard",
}
Q["ans"] = "C"
quiz.append(Q)

Q = {
    "question": "What is the currency of Japan?",
    "A":"yuan",
    "B":"won",
    "C":"yen",
    "D":"dollar",
}
Q["ans"] = "C"
quiz.append(Q)

Q = {
    "question": "Which planet is known as the Red Planet?",
    "A":"venus",
    "B":"mars",
    "C":"mercury",
    "D":"jupiter",
}
Q["ans"] = "B"
quiz.append(Q)

Q = {
    "question": "Which is the largest ocean in the world?",
    "A":"atlantic ocean",
    "B":"indian ocean",
    "C":"arctic ocean",
    "D":"pacific ocean"
}
Q["ans"] = "D"
quiz.append(Q)

Q = {
    "question": "Who invented the telephone?",
    "A":"Thomas edison",
    "B":"Nikola tesla",
    "C":"Alexander graham bell",
    "D":"James watt",
}
Q["ans"] = "C"
quiz.append(Q)
while True:
    correct = 0
    wrong = 0

    player = input ("enter your name :")

    start= input("start the game?(yes/no):").lower()
    if start == "yes":
        for Q in quiz:
            print("Q.",Q["question"])
            print("A.",Q["A"])
            print("B.",Q["B"])
            print("C.",Q["C"])
            print("D.",Q["D"])
            ans = input("chose a option:").upper()
            if ans == Q["ans"]:
                print("correct")
                correct += 1
            else:
                print("wrong")
                wrong += 1
                print("correct answer:",Q["ans"])

        print("Total correct:",correct)
        print("Total wrong:",wrong)

    else:
        print("exit")
        break

    again = input("do you want to play again?(yes/no):").lower()
    if again == "yes":
        continue
    else:
        break



    





