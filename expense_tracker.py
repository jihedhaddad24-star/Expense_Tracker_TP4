
expenses = []

def add_expense():
    description = input("Description: ")

    try:
        amount = float(input("Amount: "))
        expenses.append({
            "description": description,
            "amount": amount
        })
        print("Expense added successfully!")
    except ValueError:
        print("Invalid amount!")

def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['description']} - {expense['amount']:.2f}")

def show_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total: {total:.2f}")

def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            print(f"{removed['description']} deleted successfully!")
        else:
            print("Invalid expense number!")
    except ValueError:
        print("Please enter a valid number!")

def show_average():
    if not expenses:
        print("No expenses found.")
        return

    average = sum(e["amount"] for e in expenses) / len(expenses)
    print(f"Average: {average:.2f}")

def main():
    print("\n===== SMART PERSONAL EXPENSE TRACKER =====")

    while True:
        print("\n1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_average()
        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()
