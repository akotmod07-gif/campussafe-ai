accounts = {}
deposit ={}


while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Create Account
    if choice == "1":
        account_no = input("Enter Account Number: ")

        if account_no in accounts:
            print("Account already exists!")

        else:
            name = input("Enter Name: ")
            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                print("Invalid balance!")
            else:
                accounts[account_no] = {
                    "name": name,
                    "balance": balance
                }
                print("Account Created Successfully!")

    # Deposit Money
    elif choice == "2":
        account_no = input("Enter Account Number: ")

        if account_no in accounts:
            amount = float(input("Enter Deposit Amount: "))

            if amount > 0:
                accounts[account_no]["balance"] += amount
                print("Money Deposited Successfully!")
            else:
                print("Enter a valid amount!")
        else:
            print("Account Not Found!")

    # Withdraw Money
    elif choice == "3":
        account_no = input("Enter Account Number: ")

        if account_no in accounts:
            amount = float(input("Enter Withdraw Amount: "))

            if amount <= 0:
                print("Enter a valid amount!")
            elif amount <= accounts[account_no]["balance"]:
                accounts[account_no]["balance"] -= amount
                print("Withdrawal Successful!")
            else:
                print("Insufficient Balance!")
        else:
            print("Account Not Found!")

    # Check Balance
    elif choice == "4":
        account_no = input("Enter Account Number: ")

        if account_no in accounts:
            print("Account Holder:", accounts[account_no]["name"])
            print("Available Balance: ₹",
                  accounts[account_no]["balance"])
        else:
            print("Account Not Found!")

    # Exit
    elif choice == "5":
        print("Thank You for Using Bank Management System!")
        break

    else:
        print("Invalid Choice! Try Again.")
        
        