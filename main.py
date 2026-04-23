from storage import load_data, save_data
from finance import add_income, add_expense, calculate_balance 


transactions = load_data()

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
            
            add_income(transactions, amount, desc)
            save_data(transactions)
            
            print("\nIncome Added Successfully!")
            input("\nPress Enter to continue...")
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

            add_expense(transactions, amount, desc)
            save_data(transactions)

            print("\nExpense Added Successfully!")
            input("\nPress Enter to continue...")
            break

    elif choice == 3:
        print("\n===== Transactions =====\n")

        if not transactions:
            print("No Transactions Found!")

        else:
            print("-" * 40)
            for t in transactions:
                print(f"{t['type']:<8} | ₹{t['amount']:^10} | {t['desc']}")
            print("-" * 40)

            input("\nPress Enter to continue...")

    elif choice == 4:
        print("\n===== Balance =====\n")

        if not transactions:
            print("No Transactions Found!")
            input("\nPress Enter to continue...")
        else:
            income, expense, balance = calculate_balance(transactions)

            if balance < 0:
                print("\n" + "!"*70)
                print(f"⚠️  ALERT: You have overspent! Your current balance is -₹{abs(balance):,.2f}")
                print("!"*70)

            income_val = f"₹{income:,.2f}"
            expense_val = f"₹{expense:,.2f}"
            balance_val = f"₹{balance:,.2f}"

            print("\n" + "="*35)
            print(f"{'FINANCIAL SUMMARY':^35}")
            print("="*35)

            print(f" Total Income   : {income_val:>17}")
            print(f" Total Expenses : {expense_val:>17}")
            print("-" * 35)
            print(f" CURRENT BALANCE: {balance_val:>17}")

            print("="*35)

            input("\nPress Enter to continue...")
        
    elif choice == 5:
        print("\nExiting...")
        break

    else:
        print("\nChoose from (1-5) only...\n")