print("=====EXPRENSE TRACKER=====")

Expense_list = []
file = open("expense.txt",'r')
for line in file:
    data = line.strip().split(',')
    expense = {
        "category":data[0],
        "amount":float(data[1])
    }
    Expense_list.append(expense)
file.close()

def save_data():
    file = open("expense.txt", "w")
    for expense in Expense_list:
        file.write(
            f"{expense['category']},{expense['amount']}\n"
        )
    file.close()

while True:
    print('1-Add Expense')
    print('2-View All Expenses')
    print('3-Search Expenses')
    print('4-Show Total Expenses')
    print('5-Catory-wise report')
    print('6-Delete Expense')
    print('7-Exit')

    print("Select your choice from above menu..☝️")
    your_choice = input("ENTER YOUR CHOICE :")

    if your_choice == '1': 
        category = input("Enter Catogery : ")
        amount = float(input("Enter Amount : ")) 
        expense = {
            'category' : category,
            'amount' : amount
        }
        Expense_list.append(expense)
        save_data()
        print("Expense added succesfully")
        
    elif your_choice == '2':
        if len(Expense_list) == 0:
            print("NO Expense Added")
        else:
            for ds in Expense_list:
                print(ds)

                
    elif your_choice == '3':
        search_expense = input("Search your expense category : ")
        found = False
        for t in Expense_list:
            if search_expense == t['category']:
                print(t)
                found = True
        if found == False:
            print(f"Entered category '{search_expense}' is not in the list.")

    elif your_choice == '4':
        sum = 0
        for i in Expense_list:
            sum += i['amount']
        print(f"The sum of total expense is {sum}")

    elif your_choice == '5':
        report = {}
        for i in Expense_list:
            category = i["category"]
            amount = i["amount"]
            if category in report:
                report[category] += amount
            else:
                report[category] = amount
        print("===== CATEGORY REPORT =====")
        for cat in report:
            print(cat, "=", report[cat])

    elif your_choice == '6':
        delete_expense = input("ENter the expense that you want to delete :")
        for d in Expense_list:
            if delete_expense == d['category']:
                Expense_list.remove(d)
                save_data()
                print("DELETE SUCCESSFULLY..")
                break
        else:
            print(f"category {delete_expense} not found ")
    
    elif your_choice == '7':
        print("Thanks...")
        break

    else:
        print(f"Option {your_choice} is not available.")

