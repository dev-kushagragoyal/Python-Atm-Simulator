import random

balance = 5000
dth_bill = random.randint(100,200)
 
def options():

    print('''
1 == Check balance
2 == Deposit money
3 == Withdraw money
4 == Pay DTH bill 
5 == Logout
          ''')
    
    print()

def option1():

    print(f"Current balance of your account is: {balance}")
    print()

def option2():

    option1()
    global balance
    deposit_money = int(input("Enter the amount you want to deposit: "))
    print()

    balance += deposit_money

    option1()

def option3():

    option1()
    global balance
    withdraw_money = int(input("Enter the amount you want to withdraw: "))
    print()

    balance -= withdraw_money

    option1()

def option4():

    option1()
    global balance
    print(f"DTH bill of this month is: {dth_bill}")
    print()

    balance -= dth_bill

    option1()

def option5():

    print("Thanks For Using PyATM")
    print()

while True:

    options()

    user_choice = int(input("Enter your choice: "))
    print()

    if user_choice == 1:
        option1()

    elif user_choice == 2:
        option2()

    elif user_choice == 3:
        option3()

    elif user_choice == 4:
        option4()

    elif user_choice == 5:
        option5()
        break

    else:
        print("Please enter valid option")
        print()