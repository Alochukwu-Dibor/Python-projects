#An expense tracker that takes expenses, returns list of expenses, total expenses and filter expenses by category based on choice.

#a function to store expenses
def store_expenses(expenses, amount, category):
    expenses.append({'amount': amount, 'category': category})
def list_of_expenses(expenses):
    for expense in expenses:
        print(f'Amount: {expense["amount"]}, Category: {expense["category"]}')
def total_expenses(expenses):
    return sum(map(lambda expense: expense['amount'], expenses))
def filter_by_category(expenses, category):
    return filter(lambda expense: expense['category'] == category, expenses)

def main():
    expenses = []
    while True:
        print('\nExpense Tracker')
        print('1. Add an expense')
        print('2. List all expenses')
        print('3. Show total expenses')
        print('4. Filter expenses by category')
        print('5. Exit')
        choice = input('Enter your choice: ')
        if choice == '1':
            amount = float(input('Enter amount: '))
            category = input('Enter category: ')
            store_expenses(expenses, amount, category)
        elif choice == '2':
            list_of_expenses(expenses)
        elif choice == '3':
            print('Total expenses: ', total_expenses(expenses))
        elif choice == '4':
            category = input('Enter category to filter: ')
            print(f'Expenses from category: ')
            expenses_from_category = filter_by_category(expenses, category)
            list_of_expenses(expenses_from_category)
        elif choice == '5':
            break
        else:
            print('Enter valid input')

main()
