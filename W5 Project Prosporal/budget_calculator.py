
import csv

transactions = []

def get_transaction():
    while True:
        transaction_type = input(
            "What type of transaction? (income/expense): "
        ).strip().lower()

        if transaction_type in ["income", "expense"]:
            break

        print("Please enter income or expense.")

    category = input("What's the category? ").strip()

    while True:
        try:
            amount = float(input("Enter the amount: "))

            if amount > 0:
                break

            print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    return {
        "type": transaction_type,
        "category": category,
        "amount": amount
    }

def calculate_total_income(transactions):
    total = 0
    for transaction in transactions:
        if transaction["type"] == "income":
            total += transaction["amount"]
    return total

def calculate_total_expenses(transactions):
    total = 0
    for transaction in transactions:
        if transaction["type"] == "expense":
            total += transaction["amount"]
    return total

def calculate_balance(transactions):
    income = calculate_total_income(transactions)
    expenses = calculate_total_expenses(transactions)
    return income - expenses

def summarize_expenses_by_category(transactions):
    summary = {}

    for transaction in transactions:
        if transaction["type"] == "expense":
            category = transaction["category"]
            amount = transaction["amount"]

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    return summary

def save_transactions(transactions):
    with open("transactions.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["type", "category", "amount"]
        )
        writer.writeheader()
        writer.writerows(transactions)

def load_transactions():
    try:
        with open("transactions.csv", "r") as file:
            reader = csv.DictReader(file)
            loaded_transactions = []

            for row in reader:
                row["amount"] = float(row["amount"])
                loaded_transactions.append(row)

            return loaded_transactions

    except FileNotFoundError:
        return []

def display_budget_summary(transactions):
    income = calculate_total_income(transactions)
    expenses = calculate_total_expenses(transactions)
    balance = calculate_balance(transactions)

    print("\n===== PERSONAL BUDGET SUMMARY =====")
    print(f"Total income:   ${income:.2f}")
    print(f"Total expenses: ${expenses:.2f}")
    print(f"Your balance:   ${balance:.2f}")

    print("\nExpenses by category:")

    summary = summarize_expenses_by_category(transactions)

    for category, amount in summary.items():
        print(f"{category}: ${amount:.2f}")

    print("===================================")

def main():
    transactions.extend(load_transactions())

    while True:
        transaction = get_transaction()
        transactions.append(transaction)

        answer = input("Add another transaction? (yes/no): ")

        if answer.lower() == "no":
            break

    print("Your transactions:")
    print(transactions)

    display_budget_summary(transactions)

    save_transactions(transactions)
    print("Transactions saved successfully!")

if __name__ == "__main__":
    main()
