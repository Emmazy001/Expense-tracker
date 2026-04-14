import json
import os

def initialize_file():
    if not os.path.exists("expenses.json"):
        with open("expenses.json","w") as f:
            json.dump([],f)

def add_expenses():
    while True:
        try:
            amount=float(input("Enter amount of expense: "))
            break
        except ValueError:
            print("Please enter a numeric value")
    category=input("Enter the category of expense: ")
    description=input("Add a description of expense: ")
    data={
        "amount":amount,
        "category":category,
        "description":description
        }
    with open("expenses.json","r") as f:
        update=json.load(f)
    update.append(data)
    with open("expenses.json","w") as f:
        json.dump(update,f,indent=4)

def view_expenses():
    with open("expenses.json","r") as f:
        expenses=json.load(f)
    if not expenses:
        print("No expenses added")
    else:
        for expense in expenses:
            print(f'amount: {expense['amount']}| category: {expense["category"]}| description: {expense["description"]}')

def main():
    initialize_file()
    while True:
        print("Welcome to Expense Tracker")
        print('1.Add Expense')
        print('2.View Expense')
        print('3.Exit')
        try:
            choice=int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a numeric value")
            continue
        if choice==1:
            add_expenses()
        elif choice==2:
            view_expenses()
        elif choice==3:
            return
        else:
            print("Please enter a valid choice")


main()



