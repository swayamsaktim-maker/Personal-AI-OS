print("-"*10, "ATM machine" , "-"*10)
balance = 50000
password = 8480

def check_balance():
    print(balance)

def deposite():
    global balance
    amount = float(input("enter the value:"))
    balance += amount
    print("deposite successful")
    print("curreent balance", balance)

def withdrawl():
    global balance
    amount = float(input("enter the value:"))
    if amount <= balance:
        balance -= amount
        print("withdrawl successful")
        print("current balance:",balance)
    else:
        print("insufficent balance")

pin = int(input("enter your pin:"))
if pin == password:

    while True:
        print("1.check_balance")
        print("2.deposite")
        print("3.withdrawl")
        print("4.exit")

        choice = int(input("enter the choice:"))

        if choice == 1 and password == pin:
            check_balance()
    
        elif choice == 2 and password == pin:
            deposite()

        elif choice == 3 and password == pin:
            withdrawl()

        elif choice == 4 :
            print("exit")
            break

else:
    print("wrong pin")


    




