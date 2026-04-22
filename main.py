
transactions = []
while True:
    print("\n<===== Finance Tracker =====>\n")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Show Balance")
    print("5. Exit")

    while True:
        try:
            choice = int(input("Enter Your Choice (1-5): "))
            break
        except ValueError:
            print("\nChoose from (1-5) only...\n")

    if choice == 1:
        print("\n===== Add Income =====\n")

        while True:
            try:
                amount = float(input("Enter Amount (or type '0' to cancel): ₹"))
            except ValueError:
                print("\nEnter Digit Only!\n")
                continue

        
            if amount == 0:
                break

            desc = input("Enter Description: ")
            transaction = {
                "type" : "Income",
                "amount" : amount,
                "desc" : desc
            }
            
            transactions.append(transaction)
            
            print("\nIncome Added Successfully!")
            break
    
    elif choice == 2:
        print("\n===== Add Expense =====\n")

        while True:
            try:
                amount = float(input("Enter Amount (or type '0' to cancel): ₹"))
            except ValueError:
                print("\nEnter Digit Only!\n")
                continue

            if amount == 0:
                break

            desc = input("Enter Description: ")

            transaction = {
                "type" : "Expense",
                "amount" : amount,
                "desc" : desc
            }

            transactions.append(transaction)

            print("\nExpense Added Successfully!")
            break

    elif choice == 3:
        print("\n===== Transactions =====\n")

        if not transactions:
            print("No Transactions Found!")

        else:
            for t in transactions:
                print(f"{t['type']:<8} | ₹{t['amount']:^10} | {t['desc']}")

    elif choice == 4:
        print("\n===== Balance =====\n")

        if not transactions:
            print("No Transactions Found!")
        else:
            income = 0
            expense = 0

            for t in transactions:
                if t["type"] == "Income":
                    income += t["amount"]
                else:
                    expense += t["amount"]

            balance = income - expense

        print("----------------------------------")
        print(f"Total Income: ₹{income:.2f}")
        print("----------------------------------")
        print(f"Total Expense: ₹{expense:.2f}")
        print("----------------------------------")
        print(f"Remaining Balance: ₹{balance:.2f}")
        print("----------------------------------")
        
    elif choice == 5:
        print("\nExiting...")
        break

    else:
        print("\nChoose from (1-5) only...\n")