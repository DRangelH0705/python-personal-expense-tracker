import json
import sys
import math
from pathlib import Path

BASE_DIR = Path(__file__).parent
EXPENSES_FILE = BASE_DIR / 'personal_expenses.json'

tracked_expenses = {
    "Food": [],
    "Bills": [],
    "Gas": [],
    "Entertainment": []
}

try:
    with open(EXPENSES_FILE, 'r') as file:
        tracked_expenses = json.load(file)

except FileNotFoundError:
    pass

except json.JSONDecodeError:
    print('Error: The File Contains Corrupted Data.')
    sys.exit()

if not isinstance(tracked_expenses, dict) or set(tracked_expenses) != {"Food", "Bills", "Gas", "Entertainment"}:
    print("Error: Invalid Expense Data.")
    sys.exit()

for category in tracked_expenses:
    if not isinstance(tracked_expenses[category], list):
        print("Error: Invalid Expense Data.")
        sys.exit()

    for item in tracked_expenses[category]:
        if (
            not isinstance(item, dict)
            or not isinstance(item.get("name"), str)
            or not item["name"].strip()
            or not isinstance(item.get("price"), (int, float))
            or isinstance(item.get("price"), bool)
            or not math.isfinite(item["price"])
            or item["price"] <= 0
        ):
            print("Error: Invalid Expense Data.")
            sys.exit()

def add_expense(tracked_expenses):
    print()
    print("====================================")
    print("           ADD AN EXPENSE")
    print("====================================")
    print()
    
    category_name = input("Food, Bills, Gas, or Entertainment?: ").strip().capitalize()
    
    while category_name not in tracked_expenses:
        print("Error: Category Name Does Not Exist. Try Again")
        category_name = input("Food, Bills, Gas, or Entertainment?: ").strip().capitalize()
            
    while True:
        item_of_purchase = input("What did you buy?: ").strip()

        if not item_of_purchase:
            print('Error: Expense name cannot be empty!')
            continue
        else:
            break
    
    while True:
        try:
            price_of_item = float(input("What was the price?: "))
    
            if not math.isfinite(price_of_item) or price_of_item <= 0:
                print("Error: An Expense Cannot Be Negative or 0. Please Try Again.")
                continue
    
            else:
                break
    
        except ValueError:
            print("Error: Please enter a valid number.")
                    
            
    tracked_expenses[category_name].append({
        "name": item_of_purchase,
        "price": price_of_item
    })
    
    with open(EXPENSES_FILE, 'w') as file:
        json.dump(tracked_expenses, file, indent=4)
    
    print("Expense Was Added Successfully!")
    print("------------------------------------")
    print()

def view_expenses(tracked_expenses):
    print()
    print("====================================")
    print("           YOUR EXPENSES")
    print("====================================")
    print()
    
    for category in tracked_expenses:
        print(f'{category}:')

        if not tracked_expenses[category]:
            print("    No Expenses Yet")

        else:
            for item in tracked_expenses[category]:
                print(f"   {item['name']} | Price: ${item['price']:.2f}")

        print()

def view_total_spent(tracked_expenses):
    print()
    print("====================================")
    print("          TOTAL SPENDING")
    print("====================================")
    print()
    
    total_spent = 0
        
    for category in tracked_expenses:
        for item in tracked_expenses[category]:
            total_spent += item["price"]
        
    print(f"Your total spending is: ${total_spent:.2f}")
    print()
    print("------------------------------------")
    print()

def view_spending_by_category(tracked_expenses):
    print()
    print("====================================")
    print("        SPENDING BY CATEGORY")
    print("====================================")
    print()
    
    for category in tracked_expenses:
        category_total = 0
                
        for item in tracked_expenses[category]:
            category_total += item["price"]

        print(f"{category}: ${category_total:.2f}")

    print()
    print("------------------------------------")
    print()


while True:
    print("====================================")
    print("      PERSONAL EXPENSE TRACKER")
    print("====================================")
    print()
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Spending by Category")
    print("5. Exit")
    print("------------------------------------")

    try:
        user_selection = int(input("Choose a listed option: "))

    except ValueError:
        print("Error: Your Option Should Be a Number. Try Again.")
        continue

    if user_selection == 1:
        add_expense(tracked_expenses)

    elif user_selection == 2:
        view_expenses(tracked_expenses)

    elif user_selection == 3:
        view_total_spent(tracked_expenses)

    elif user_selection == 4:
        view_spending_by_category(tracked_expenses)
        
    elif user_selection == 5:
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid selection. Please try again.")

    