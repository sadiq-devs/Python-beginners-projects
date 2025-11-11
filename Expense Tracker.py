
expenses = []


def add_expense():
    amount = int(input("Enter an amount: "))
    category = input("Enter a category: ")
    expense = {"category": category, "amount": amount}
    expenses.append(expense)
    print("Expense added")

def view_expense():
    if expenses:
        print("Expenses: ")
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expenses}")
    else:
        print("No Expenses")

def del_expense():
    user_input = int(input("Enter expense to delete: "))
    del expenses[user_input]
    print("Deleted Successfully")
    

def main():
    while True:
        print("1.   Add Expense")
        print("2.   View Expense")
        print("3.   Delete Expense")
        print("4.   Quit")

        choice = input("Enter a choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expense()
        elif choice == "3":
            del_expense()
        elif choice == "4":
            break

if __name__ =="__main__":
    main() 
