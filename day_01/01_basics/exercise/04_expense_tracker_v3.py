# TODO: Ask the user for three values
print("Enter Expenses 1")
expense_1 = int(input())
print("Enter Expenses 2")
expense_2 = int(input())
print("Enter Expenses 3")
expense_3 = int(input())

# TODO: Then, print each information one line at a time
print(expense_1)
print(expense_2)
print(expense_3)

total = expense_1 + expense_2 + expense_3
print(total)

# TODO: Format this part using f-strings
final = f"{expense_1} + {expense_2} + {expense_3} = {total}"
print(final)
