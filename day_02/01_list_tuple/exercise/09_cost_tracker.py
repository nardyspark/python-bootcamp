def spend(expenses):
    new_expense=int(input("New Expenses:"))
    expenses.append(new_expense)

def refund(expenses):
    """TODO: Remove the last cost added (if any)"""
    if len(expenses)> 0:
        expenses.pop(-1)

def show(expenses):
    """TODO: Print the current list of expenses and total"""
    print(expenses)

def main():
    running = True
    current_expenses = []

    while running:
        command = input("Command: ").upper()
        if command == "spend":
            spend(current_expenses)
        elif command=="refund":
            refund(current_expenses)
        elif command=="show":
            show(current_expenses)
        else:
            running=False
main()
