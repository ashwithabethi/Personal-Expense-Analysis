import pandas as pd
from database import get_connection

def add_expense(date, category, amount, description, payment):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO expenses (expense_date, category, amount, description, payment_method) VALUES (%s,%s,%s,%s,%s)",
        (date, category, float(amount), description, payment)
    )
    conn.commit()
    cur.close()
    conn.close()

def get_expenses():
    conn = get_connection()
    df = pd.read_sql(
        "SELECT id, expense_date, category, amount, description, payment_method FROM expenses ORDER BY expense_date DESC, id DESC",
        conn
    )
    conn.close()
    return df

def delete_expense(expense_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id=%s", (expense_id,))
    conn.commit()
    cur.close()
    conn.close()
