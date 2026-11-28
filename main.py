# Personal Expense & Pocket Money Tracker

print("=== Welcome to your Personal Expense Tracker ===")

expenses = []
budget = float(input("Enter your total monthly budget / pocket money (e.g., 5000): "))

while True:
    print("\n--- Menu ---")
    print("1. Add an Expense")
    print("2. View All Expenses")
    print("3. Check Remaining Balance")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")
    
    if choice == '1':
        item = input("Enter expense name (e.g., Lunch, Bus fare): ")
        amount = float(input("Enter amount: "))
        expenses.append({"item": item, "amount": amount})
        print(f"✅ Added: {item} for Rs. {amount}")
        
    elif choice == '2':
        print("\n--- Your Expenses List ---")
        if not expenses:
            print("No expenses recorded yet.")
        else:
            for exp in expenses:
                print(f"• {exp['item']}: Rs. {exp['amount']}")
                
    elif choice == '3':
        total_spent = sum(exp['amount'] for exp in expenses)
        remaining = budget - total_spent
        print(f"\n--- Budget Summary ---")
        print(f"Total Budget: Rs. {budget}")
        print(f"Total Spent: Rs. {total_spent}")
        print(f"Remaining Balance: Rs. {remaining}")
        if remaining < 0:
            print("⚠️ Alert: You have exceeded your budget!")
        else:
            print("👍 Great job managing your finances!")
            
    elif choice == '4':
        print("Exiting Expense Tracker. Keep up the great coding journey!")
        break
    else:
        print("❌ Invalid choice! Please select between 1 and 4.")