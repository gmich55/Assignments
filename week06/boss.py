import csv
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CATEGORIES_FILE = os.path.join(BASE_DIR, "categories.csv")
EXPENSES_FILE = os.path.join(BASE_DIR, "expenses.csv")


def load_categories():
    categories = []
    with open(CATEGORIES_FILE, "r", newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            if row and row[0].strip():
                categories.append(row[0].strip())
    return categories


def load_expenses():
    if not os.path.exists(EXPENSES_FILE):
        return []
    with open(EXPENSES_FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def choose_category(categories):
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")
    while True:
        choice = input("Choose category number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(categories):
            return categories[int(choice) - 1]
        print("Invalid choice, try again.")


def add_expense(categories):
    category = choose_category(categories)

    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                break
            print("Amount must be positive.")
        except ValueError:
            print("Please enter a number.")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_exists = os.path.exists(EXPENSES_FILE)
    with open(EXPENSES_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["category", "amount", "datetime"])
        writer.writerow([category, amount, now])

    print(f"Added {amount:.2f} to {category}.")


def total_of_category(categories):
    category = choose_category(categories)
    total = 0
    for exp in load_expenses():
        if exp["category"] == category:
            total += float(exp["amount"])
    print(f"Total expenses for {category}: {total:.2f}")


def total_expenses():
    total = 0
    for exp in load_expenses():
        total += float(exp["amount"])
    print(f"Total expenses: {total:.2f}")


def main():
    categories = load_categories()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. Total expenses of category")
        print("3. Total expenses")
        print("0. EXIT")
        option = input("Choose an option: ")

        if option == "1":
            add_expense(categories)
        elif option == "2":
            total_of_category(categories)
        elif option == "3":
            total_expenses()
        elif option == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()