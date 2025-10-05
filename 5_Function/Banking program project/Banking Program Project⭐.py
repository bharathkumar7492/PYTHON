#                                >> BANKING PROGRAM <<

user_password = {"scott" : 1234, "adam" : 5678}
user_pin = {"scott": 1111, "adam": 2222}
user_amount = {"scott": 1000, "adam": 2000}

def signup():
    user_name = input("Enter user_name : ")
    password = int(input("Create password : "))
    pin = int(input("Create pin : "))
    amount = int(input("Enter the amount to deposit : "))

    if user_name not in user_password:
        user_password[user_name] = password
        user_pin[user_name] = pin
        user_amount[user_name] = amount
        print("-" * 25)
        print("🤩 Account created successfully 🤩")
        print("-" * 25)

    else:
        print("-" * 25)
        print("User name already exit..")
        print("-" * 25)


def login():
    user_name = input("Enter the user_name : ")

    if user_name in user_password:
        password = int(input("Enter your password : "))

        if password == user_password[user_name]:

            print("-"*25)
            print(f"Welcome {user_name} please select the below option")
            print("-" * 25)
            print(f"1.deposit\n2.withdraw\n3.balance    ")
            option = input("Enter the option (1-3) : ")

            if option == "1":
                deposit(user_name)
            elif option == "2":
                withdraw(user_name)
            elif option == "3":
                balance(user_name)
            else:
                print("-" * 25)
                print("❌❌ Invalid option ❌❌")
                print("-" * 25)

        else:
            print("-" * 25)
            print("❌❌ invalid password ❌❌")
            print("-" * 25)
    else:
        print("-" * 25)
        print("User name does not exit..")
        print("-" * 25)
        print("Enter user_name to create account..👇🏻")
        signup()

def deposit(user_name):

    amount = int(input("Enter the amount to deposit : "))
    if amount >0:
        pin = int(input("Enter your pin : "))

        if pin == user_pin[user_name]:
            user_amount [user_name] = user_amount[user_name] + amount
            print("-" * 25)
            print(f"Amount {amount} rs deposited successfully\nYour available balance is Rs.{user_amount[user_name]} ")
            print("-" * 25)
        else:
            print("-" * 25)
            print("❌❌ Invalid pin ❌❌")
            print("-" * 25)
    else:
        print("-" * 25)
        print("❌❌ Deposit amount should be greater than 0 ❌❌ ")
        print("-" * 25)

def withdraw(user_name):

    amount = int(input("Enter the amount to withdraw : "))
    if amount > 0 :
        pin = int(input("Enter your pin : "))

        if pin == user_pin[user_name]:

            if amount <= user_amount[user_name]:
                user_amount[user_name] = user_amount[user_name] - amount
                print(f"Amount debited successfully\nYour available balance is Rs.{user_amount[user_name]}")
            else:
                print("Insufficient balance")

        else:
            print("Invalid pin..")
    else:
        print("-" * 25)
        print("❌❌ Withdraw amount should be greater than 0 ❌❌ ")
        print("-" * 25)


def balance(user_name):
    pin = int(input("Enter your pin : "))

    if pin == user_pin[user_name]:
        print("-" * 25)
        print(f"Your available balance is Rs.{user_amount[user_name]}")
        print("-" * 25)
    else:
        print("-" * 25)
        print("Invalid pin❌❌")
        print("-" * 25)


is_running = True

while is_running:

    print("-"*25)
    print("Welcome to JOY Bank")
    print("-"*25)

    print(f"1.login \n2.signup \n3.Exit")
    choice = input("Enter your option (1-3) :")
    print("-" * 25)

    if choice == "1":
        login()
    elif choice == "2":
        signup()
    elif choice == "3":
        is_running = False
    else:
        print("-" * 25)
        print("Invalid option entered..")
        print("-" * 25)
        choice = input("Enter your option (1 or 3) :")
        print("-" * 25)

