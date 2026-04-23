def add_income(transactions, amount, desc):
    transaction = {
        "type" : "Income",
        "amount" : amount,
        "desc" : desc
    }

    transactions.append(transaction)

def add_expense(transactions, amount, desc):
    transaction = {
        "type" : "Expense",
        "amount" : amount,
        "desc" : desc 
    }

    transactions.append(transaction)

def calculate_balance(transactions):
    income = 0
    expense = 0

    for t in transactions:
        if t["type"] == "Income":
            income += t["amount"]
        else:
            expense += t["amount"]

    return income, expense, income - expense