# python banking program

def show_balance(balance):
    print(f"Your balance is ${balance:.2f}.")

def deposit():
    amount = float(input("Enter amount to deposit: "))
    if amount < 0:
        print("Invalid amount.")
        return 0
    else:
        return amount

def withdraw(balance):
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        print("Insufficient balance.")
        return 0
    elif amount < 0:
        print("Amount must be greater than 0.")
        return 0
    else:
        return amount
def main():
    balance = 0
    is_running = True

    while is_running:
        print("---------------------------")
        print("      Banking program      ")
        print("---------------------------")
        print("1. Show balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print("---------------------------")
        choice = input("Enter your choice (1 - 4): ")
        print("---------------------------")

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -= withdraw(balance)
        elif choice == "4":
            is_running = False
        else:
            print("-----------------------------")
            print("That is not a valid choice.")
            print("-----------------------------")
    print("---------------------------")
    print("Thank you for using this program! Have a nice day!")
    print("---------------------------")
if __name__ == "__main__":
    main()