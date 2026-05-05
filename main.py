import random
print("Your default pin is 0000 you can change it in code section")
print()

balance = 50000
pin = 0000
pin_enter = int(input("Enter your pin : "))

if pin_enter == pin:
    while True: 
        print('''
            1 == Check balance
            2 == Deposit money
            3 == Withdraw money
            4 == Pay DTH bill 
            5 == Change pin
            6 == Logout
        ''')

        # Taking input from the user for the choice
        choice = int(input("Enter your choice : "))

        if choice == 1:
            print()
            print("You have choosen option : 1")
            print()
            print("The balance of your account : ",balance)

        elif choice == 2:
            print()
            print("You have choosen option : 2")
            print()
            print("The balance of your account is : ",balance)
            print()
            deposit = int(input("Enter the deposit amount : "))
            print()
            balance = deposit + balance
            print("Updated balance of your account is : ",balance) 

        elif choice == 3:
            print()
            print("You have choosen option  : 3")
            print()
            print("The balance of your account is : ",balance)
            print()
            withdrwal = int(input("Enter the withdrawl amount : "))
            print()
            balance = balance - withdrwal
            print("Updated balance of your account is : ",balance)

        elif choice == 4:
            print()
            print("You have choosen option : 4")
            print()
            print("The balance of your account is : ",balance)
            print()
            bill = random.randint(1000,10000)
            print("Your DTH bill of this month is",bill)
            print()
            balance = balance - bill
            print("Updated balance of your account is : ",balance)

        elif choice == 5:
            print()
            print("You have choosen option : 5")
            print()
            confirm = int(input("Enter your oldest pin : "))
            if confirm == pin:
                print()
                new_pin = int(input("Enter your new pin : "))
                print()
                pin = new_pin
                print("Pin updated successfully")
            else:
                print()
                print("Pin mismatch")
        elif choice == 6:
            print()
            print("You have selected option : 6")
            print()
            print("You got successfully logout from the account")
            print()
            print("Thankyou")
            break
        else:
            print()
            print("Invalid option choosed")
else:
    print()
    print("Invalid pin entered")
