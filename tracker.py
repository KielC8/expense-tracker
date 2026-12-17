# Project: Expense Tracker
# Installment 6: Every Job a Function
# Author: Ezekiel Cyrus D. Cuison
# Section: DIT 3-7
# Description: Tracks expenses as records in a list, with every job in its own function.


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\t\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the goodbye footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Ezekiel Cyrus D. Cuison  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print(size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print("-" * 40)
    print("SUMMARY")
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent:.1f}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if total > budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")

    print("-" * 40)


def main():
    """Run the whole tracker."""
    print_banner()

    name = input("\nWhat's your name? ")
    tax_percent = int(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}! Let's track your expenses.")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
