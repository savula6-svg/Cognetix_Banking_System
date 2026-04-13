import os

FILE = "account.txt"

# Create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        f.write("0")

def read_balance():
    with open(FILE, "r") as f:
        return float(f.read())

def write_balance(balance):
    with open(FILE, "w") as f:
        f.write(str(balance))


# ✅ FIXED DEPOSIT FUNCTION
def deposit():
    amount = input("Enter amount to deposit: ")
    
    if not amount.isdigit():
        print("Invalid input! Enter numbers only.")
        return
    
    amount = float(amount)
    
    if amount <= 0:
        print("Amount must be positive!")
        return
    
    balance = read_balance()
    balance += amount
    write_balance(balance)
    
    print("Deposit successful!")


# ✅ FIXED WITHDRAW FUNCTION
def withdraw():
    amount = input("Enter amount to withdraw: ")
    
    if not amount.isdigit():
        print("Invalid input! Enter numbers only.")
        return
    
    amount = float(amount)
    balance = read_balance()
    
    if amount <= 0:
        print("Amount must be positive!")
    elif amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        write_balance(balance)
        print("Withdraw successful!")


def check_balance():
    print("Current Balance:", read_balance())


# MAIN MENU LOOP
while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        deposit()
    elif choice == "2":
        withdraw()
    elif choice == "3":
        check_balance()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")