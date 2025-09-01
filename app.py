
# operations
operations = (
    "1. Balance\n",
    "2. Withdraw\n",
    "3. Deposit\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Log Out"
)

# account_table
accounts = {
    12345: '6789',
    12365: '6788'
}

# user_details table
user_details = {
    12345: ["Smit", 1000, "Smitrajurkar1@gmail.com"],
    12365: ['Destination', 2000, 'Destination@jorden']
}

# login function
def login(user_name: int, password: str):
    if user_name in accounts:
        if accounts[user_name] == password:
            print("Successfully Logged in Bank App")
            return True
        else:
            print("Check your user credentials")
            return False
    else:
        print("User not found")
        return False


# balance function
def balance(user_name: int):
    if user_name in user_details:
        amount = user_details[user_name][1]
        print(f"Your current balance is: {amount}")
    else:
        print("User not found")


# withdraw function
def withdraw(user_name: int, withdraw_amount: int):
    if user_name in user_details:
        amount = user_details[user_name][1]
        if withdraw_amount <= amount:
            user_details[user_name][1] -= withdraw_amount
            print(f"Successfully withdrawn {withdraw_amount}")
            print(f"Current balance is {user_details[user_name][1]}")
        else:
            print("Insufficient balance")
    else:
        print("User not found")


# deposit function
def deposit(user_name: int, deposit_amount: int):
    if user_name in user_details:
        user_details[user_name][1] += deposit_amount
        print(f"Successfully deposited {deposit_amount}")
        print(f"Current balance is {user_details[user_name][1]}")
    else:
        print("User not found")


# transfer function
def transfer(user_name: int, to_account: int, transfer_amount: int):
    if user_name in user_details:
        if to_account in user_details:
            amount = user_details[user_name][1]
            if transfer_amount <= amount:
                user_details[user_name][1] -= transfer_amount
                user_details[to_account][1] += transfer_amount
                print(f"Successfully transferred {transfer_amount} to {to_account}")
                print(f"Your current balance is {user_details[user_name][1]}")
            else:
                print("Insufficient balance for transfer")
        else:
            print(f"{to_account} not found")
    else:
        print(f"{user_name} not found")


# history function
def history(user_name: int):
    print("Mini statement (Feature not yet implemented)")
    # You can add transaction logs here


# logout function
def logout():
    print("User successfully logged out")
    exit()


# main function
if __name__ == "__main__":
    print("Welcome To Bank App")
    account = int(input("Please enter your account number: "))
    password = input("Enter password: ")

    if login(user_name=account, password=password):
        while True:
            print(*operations)
            choice = int(input("Please select your operation: "))

            if choice == 1:
                balance(user_name=account)

            elif choice == 2:
                amount = int(input("Please enter your withdraw amount: "))
                withdraw(user_name=account, withdraw_amount=amount)

            elif choice == 3:
                amount = int(input("Please enter your deposit amount: "))
                deposit(user_name=account, deposit_amount=amount)

            elif choice == 4:
                receiver_account = int(input("Please enter receiver account number: "))
                amount = int(input("Please enter transfer amount: "))
                transfer(user_name=account, to_account=receiver_account, transfer_amount=amount)

            elif choice == 5:
                history(user_name=account)

            elif choice == 6:
                logout()

            else:
                print("Please enter a number between 1 to 6")