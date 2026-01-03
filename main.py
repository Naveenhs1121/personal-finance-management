from database import create_user_table, register_user, login_user, user_exists
from database import create_user_table, create_transaction_table
from database import add_transaction
from database import get_all_transactions
from database import update_transaction
from database import delete_transaction
from database import get_financial_summary
from database import get_category_summary
from database import get_transactions_by_date
from database import create_budget_table
from database import set_budget
from database import get_budget_for_category, get_total_expense_for_category
from database import backup_database, restore_database
#personal finance 
create_user_table()
create_transaction_table()
create_budget_table()

def do_register():
    print("=== REGISTER ===")
    username = input("Choose username: ").strip()
    if user_exists(username):
        print("❗ Username already exists. Choose another.")
        return
    password = input("Choose password: ").strip()
    register_user(username, password)
    print("✅ Registered!")

def do_login():
    print("=== LOGIN ===")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    if login_user(username, password):
        print("🔓 Login successful — welcome", username)
    else:
        print("❌ Login failed. Check username/password.")
def add_transaction_menu():
    print("=== ADD TRANSACTION ===")
    t_type = input("Type (income/expense): ").strip().lower()
    category = input("Category (Food/Rent/Salary/Travel): ").strip()
    amount = float(input("Amount: "))
    description = input("Description: ").strip()

    add_transaction(t_type, category, amount, description)

    if t_type == "expense":
        budget = get_budget_for_category(category)
        total_spent = get_total_expense_for_category(category)

        if budget is not None and total_spent > budget:
            print("🚨 WARNING: Budget exceeded for", category)

    print("✅ Transaction added successfully!")

def main():
    while True:
        print(
            "\n1) Register\n"
            "2) Login\n"
            "3) Add Transaction\n"
            "4) View Transactions\n"
            "5) Update Transaction\n"
            "6) Delete Transaction\n"
            "7) View Financial Summary\n"
            "8) Category-wise Report\n"
            "9) Date-wise Report\n"
            "10) Set Budget\n"
            "11) Backup Database\n"
            "12) Restore Database\n"
            "13) Exit"
        )








        choice = input("Choose: ").strip()
        if choice == "1":
            do_register()
        elif choice == "2":
            do_login()
        elif choice == "3":
            add_transaction_menu()
        elif choice == "4":
            view_transactions()
        elif choice == "5":
            update_transaction_menu()
        elif choice == "6":
            delete_transaction_menu()
        elif choice == "7":
            view_financial_summary()
        elif choice == "8":
            view_category_summary()
        elif choice == "9":
            view_transactions_by_date()
        elif choice == "10":
            set_budget_menu()
        elif choice == "11":
            backup_menu()
        elif choice == "12":
            restore_menu()
        elif choice == "13":
            print("Bye!")
        break







def set_budget_menu():
    print("=== SET MONTHLY BUDGET ===")
    category = input("Category (Food/Rent/Travel/etc): ").strip()
    limit_amount = float(input("Monthly limit amount: "))

    set_budget(category, limit_amount)
    print("✅ Budget set successfully!")

def view_transactions():
    print("=== ALL TRANSACTIONS ===")
    transactions = get_all_transactions()

    if not transactions:
        print("No transactions found.")
        return

    for t in transactions:
        print(f"ID: {t[0]} | Type: {t[1]} | Category: {t[2]} | Amount: {t[3]} | Note: {t[4]} | Date: {t[5]}")
def update_transaction_menu():
    print("=== UPDATE TRANSACTION ===")
    t_id = int(input("Enter Transaction ID to update: "))
    category = input("New Category: ").strip()
    amount = float(input("New Amount: "))
    description = input("New Description: ").strip()

    update_transaction(t_id, category, amount, description)
    print("✅ Transaction updated successfully!")
def delete_transaction_menu():
    print("=== DELETE TRANSACTION ===")
    t_id = int(input("Enter Transaction ID to delete: "))
    delete_transaction(t_id)
    print("❌ Transaction deleted successfully!")
def view_financial_summary():
    print("=== FINANCIAL SUMMARY ===")
    income, expense, savings = get_financial_summary()

    print(f"Total Income  : {income}")
    print(f"Total Expense : {expense}")
    print(f"Savings       : {savings}")
def view_category_summary():
    print("=== CATEGORY WISE SUMMARY ===")
    summary = get_category_summary()

    if not summary:
        print("No transactions found.")
        return

    for category, total in summary:
        print(f"{category} : {total}")
def view_transactions_by_date():
    print("=== DATE WISE TRANSACTIONS ===")
    date = input("Enter date (YYYY-MM-DD): ").strip()

    transactions = get_transactions_by_date(date)

    if not transactions:
        print("No transactions found for this date.")
        return

    for t in transactions:
        print(f"ID:{t[0]} | Type:{t[1]} | Category:{t[2]} | Amount:{t[3]} | Note:{t[4]} | Date:{t[5]}")
def backup_menu():
    if backup_database():
        print("✅ Database backup created successfully!")
    else:
        print("❌ Backup failed (database not found).")


def restore_menu():
    confirm = input("Are you sure you want to restore from backup? (yes/no): ").strip().lower()
    if confirm == "yes":
        if restore_database():
            print("✅ Database restored successfully!")
        else:
            print("❌ Restore failed (backup not found).")

if __name__ == "__main__":
    main()

