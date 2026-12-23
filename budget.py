import streamlit as st
from datetime import date
from database import get_connection

def budget_page():
    st.title("🎯 Monthly Budget Management")
    month = date.today().strftime("%Y-%m")
    amount = st.number_input("Set monthly budget (₹)", min_value=0.0, step=500.0)
    if st.button("Save budget"):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO budgets (month_key, amount) VALUES (%s,%s) ON DUPLICATE KEY UPDATE amount=VALUES(amount)",
            (month, amount)
        )
        conn.commit()
        cur.close()
        conn.close()
        st.success(f"Budget for {month} saved.")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT amount FROM budgets WHERE month_key=%s", (month,))
    row = cur.fetchone()
    cur.execute("SELECT COALESCE(SUM(amount),0) FROM expenses WHERE DATE_FORMAT(expense_date,'%%Y-%%m')=%s", (month,))
    spent = float(cur.fetchone()[0])
    cur.close()
    conn.close()
    if row:
        limit = float(row[0])
        st.metric("Monthly budget", f"₹{limit:,.2f}")
        st.metric("Spent this month", f"₹{spent:,.2f}")
        st.progress(min(spent / limit, 1.0) if limit > 0 else 0.0)
        st.write(f"Remaining: ₹{max(limit-spent, 0):,.2f}")
