#Expense calculator

expenses = []  

def total_expenses(lst):
    total = 0

    for amount in lst:  
        total = total + amount  

    return total

while True:
    print("1. Type + to add expense")
    print("2. Type = to show total")
    print("3. Type end to exit")

    choice = input("Choose: ")

    if choice == "+":
        amount = float(input("Enter expense: "))
        expenses.append(amount)
        print("Expense added")

    elif choice == "=":
        total = total_expenses(expenses)  
        print("Total expenses:", total)

    elif choice == "end":
        break

    else:
        print("Invalid choice")