import random
import csv

def main_menu():
    print("*****BankMate*****")
    print()
    print("Press 0 to register")
    print("Press 1 to login")
    return int(input("Enter your choice here: "))

def register():
    print("Register new user")
    Fname = input("Enter your First name: ")
    Lname = input("Enter your Last name: ")
    password = input("Enter a password: ")
    address = input("Enter your address: ")
    gender = input("Enter your gender: ")
    mobile_no = input("Enter your mobile number: ")
    userid = random.randint(1000, 10000)
    print(f"Your user id is: {userid}")
    print()
    balance = 0
    print("Your current balance is 0")
    print()
    print("To deposit amount press 1")
    print()
    print("To continue to main menu press 2")
    print()
    c = int(input("Enter your choice: "))
    print()
    if c == 1:
        a = float(input("Enter the amount you want to deposit: "))
        balance = balance + a
    elif c == 2:
        start_banking_system()
    else:
        print("Enter a valid option")

    f = open("D:/DESKTOP PARODY/Coding/user.csv", 'a', newline='')
    x = csv.writer(f)
    x.writerow([Fname, Lname, password, userid, balance, address, gender, mobile_no])
    f.close()
    print("Registration successful!")
    print()

def login():
    print("Login to your account")
    print()
    user_id = input("Enter your user id: ")
    password = input("Enter your password: ")
    print()
    f = open("D:/DESKTOP PARODY/Coding/user.csv", 'r')
    x = csv.reader(f)
    for row in x:
        if row[3] == user_id and row[2] == password:
            print("Login successful!")
            user_menu(row)
            f.close()
            return
    f.close()
    print("Invalid user id or password")

def user_menu(user_data):
    print()
    while True:
        print(f"Welcome {user_data[0]} {user_data[1]}")
        print("Press 1 to deposit")
        print("Press 2 to check balance")
        print("Press 3 to view profile")
        print("Press 4 to withdraw")
        print("Press 5 to logout")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            deposit(user_data)
        elif choice == 2:
            print(f"Your current balance is {user_data[4]}")
        elif choice == 3:
            print_profile(user_data)
        elif choice == 4:
            withdraw(user_data)
        elif choice == 5:
            break
        else:
            print("Enter a valid option")

def print_profile(user_data):
    print()
    print("Profile Information")
    print()
    print(f"First Name: {user_data[0]}")
    print()
    print(f"Last Name: {user_data[1]}")
    print()
    print(f"User ID: {user_data[3]}")
    print()
    print(f"Address: {user_data[5]}")
    print()
    print(f"Gender: {user_data[6]}")
    print()
    print(f"Mobile Number: {user_data[7]}")
    print()
    print(f"Balance: {user_data[4]}")

def deposit(user_data):
    print()
    amount = float(input("Enter amount to deposit: "))
    print()
    if amount > 0:
        user_data[4] = str(float(user_data[4]) + amount)
        update_csv(user_data)
        print("Deposit successful!")
    else:
        print("Invalid deposit amount")
        
def withdraw(user_data):
    amount = float(input("Enter amount to withdraw: "))
    if 0 < amount <= float(user_data[4]):
        user_data[4] = str(float(user_data[4]) - amount)
        update_csv(user_data)
        print("Withdrawal successful!")
    else:
        print("Invalid withdrawal amount or insufficient balance")

def update_csv(user_data):
    print()
    rows = []
    f = open("D:/DESKTOP PARODY/Coding/user.csv", 'r')
    x = csv.reader(f)
    for row in x:
        if row[3] == user_data[3]:
            rows.append(user_data)
        else:
            rows.append(row)
    f.close()
    
    f = open("D:/DESKTOP PARODY/Coding/user.csv", 'w', newline='')
    x = csv.writer(f)
    x.writerows(rows)
    f.close()

def start_banking_system():
    while True:
        choice = main_menu()
        if choice == 0:
            register()
        elif choice == 1:
            login()
        else:
            print("Invalid choice. Please try again")

start_banking_system()
