import random

expenses = []

while True:
    print("EXPENSE TRACKER MENU")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Random Insight")
    print("4. Quit")
    print("----------------------------------")

    option = input("Choose option: ")

    # ADD EXPENSE
    if option == "1":
        name = input("Enter name: ")
        amount = float(input("Enter amount: "))
        date = input("Enter date (YYYY-MM-DD): ")

        # category
        if amount < 3000:
            category = "Food"
        elif amount < 10000:
            category = "Transport"
        elif amount < 20000:
            category = "Entertainment"
        else:
            category = "Major Expense"

        expense = {
            "name": name,
            "type": category,
            "amount": amount,
            "date": date
        }

        expenses.append(expense)
        print("Expense added!")

    # View expense
    elif option == "2":
        if len(expenses) == 0:
            print("No expenses yet.")
        else:
            number = 0
            for exp in expenses:
                print(number, exp["name"], exp["type"], exp["amount"], exp["date"])
                number = number + 1

            choice = input("Do you want to edit? (yes/no): ")

            if choice == "yes":
                num = int(input("Enter number: "))

                if num < len(expenses):
                    name = input("New name: ")
                    amount = input("New amount: ")
                    date = input("New date: ")

                    if name != "":
                        expenses[num]["name"] = name

                    if amount != "":
                        amt = float(amount)
                        expenses[num]["amount"] = amt

                        # update category
                        if amt < 3000:
                            expenses[num]["type"] = "Food"
                        elif amt < 10000:
                            expenses[num]["type"] = "Transport"
                        elif amt < 20000:
                            expenses[num]["type"] = "Entertainment"
                        else:
                            expenses[num]["type"] = "Major Expense"

                    if date != "":
                        expenses[num]["date"] = date

                    print("Updated!")
                else:
                    print("Invalid number")

    # Random insight
    elif option == "3":
        if len(expenses) == 0:
            print("No expenses yet.")
        else:
            exp = random.choice(expenses)
            print("Random Insight:")
            print("You spent", exp["amount"], "on", exp["name"], "on", exp["date"])

            if exp["amount"] > 15000:
                print("Was it worth it really👀!")
            else:
                print("okay! that's a fine amount👌")

    # QUIT
    elif option == "4":
        print("Ciao")
        break

    else:
        print("Wrong choice")