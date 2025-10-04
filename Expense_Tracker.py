expenses = []

while True:
    print("\n1. Add Expense\n2. View All\n3. Total\n4. Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        item = input("Item: ")
        cost = float(input("Cost: "))
        expenses.append((item, cost))
    elif ch == '2':
        for i, (item, cost) in enumerate(expenses, 1):
            print(f"{i}. {item} - ₹{cost:.2f}")
    elif ch == '3':
        total = sum(c for _, c in expenses)
        print(f"Total: ₹{total:.2f}")
    elif ch == '4':
        break
