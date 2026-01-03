import sqlite3

def get_connection():
    conn = sqlite3.connect("finance.db")
    return conn
def create_user_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()
def register_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )

    conn.commit()
    conn.close()
def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return True
    else:
        return False
def user_exists(username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM users WHERE username = ?", (username,))
    exists = cursor.fetchone() is not None

    conn.close()
    return exists
def create_transaction_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
def add_transaction(t_type, category, amount, description):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO transactions (type, category, amount, description) VALUES (?, ?, ?, ?)",
        (t_type, category, amount, description)
    )

    conn.commit()
    conn.close()
def get_all_transactions():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions")
    transactions = cursor.fetchall()

    conn.close()
    return transactions
def update_transaction(t_id, category, amount, description):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE transactions
    SET category = ?, amount = ?, description = ?
    WHERE id = ?
    """, (category, amount, description, t_id))

    conn.commit()
    conn.close()
def delete_transaction(t_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id = ?",
        (t_id,)
    )

    conn.commit()
    conn.close()
def get_financial_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'income'")
    total_income = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'expense'")
    total_expense = cursor.fetchone()[0]

    conn.close()

    total_income = total_income if total_income else 0
    total_expense = total_expense if total_expense else 0
    savings = total_income - total_expense

    return total_income, total_expense, savings
def get_category_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM transactions
    GROUP BY category
    """)

    result = cursor.fetchall()
    conn.close()
    return result
def get_transactions_by_date(date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM transactions WHERE date(created_at) = ?",
        (date,)
    )

    transactions = cursor.fetchall()
    conn.close()
    return transactions
def create_budget_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS budgets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT NOT NULL,
        monthly_limit REAL NOT NULL
    )
    """)

    conn.commit()
    conn.close()
def set_budget(category, limit_amount):
    conn = get_connection()
    cursor = conn.cursor()

    # If budget already exists, update it
    cursor.execute(
        "SELECT id FROM budgets WHERE category = ?",
        (category,)
    )
    existing = cursor.fetchone()

    if existing:
        cursor.execute(
            "UPDATE budgets SET monthly_limit = ? WHERE category = ?",
            (limit_amount, category)
        )
    else:
        cursor.execute(
            "INSERT INTO budgets (category, monthly_limit) VALUES (?, ?)",
            (category, limit_amount)
        )

    conn.commit()
    conn.close()
def get_budget_for_category(category):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT monthly_limit FROM budgets WHERE category = ?",
        (category,)
    )
    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0]
    return None


def get_total_expense_for_category(category):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT SUM(amount) FROM transactions WHERE category = ? AND type = 'expense'",
        (category,)
    )
    total = cursor.fetchone()[0]
    conn.close()

    return total if total else 0
import shutil
import os

def backup_database():
    if not os.path.exists("finance.db"):
        return False

    backup_name = "finance_backup.db"
    shutil.copy("finance.db", backup_name)
    return True
def restore_database():
    if not os.path.exists("finance_backup.db"):
        return False

    shutil.copy("finance_backup.db", "finance.db")
    return True
