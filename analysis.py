import streamlit as st
import pandas as pd
import plotly.express as px
from expense import get_expenses

def show_dashboard():
    st.title("📊 Personal Expense Dashboard")
    df = get_expenses()
    if df.empty:
        st.info("Add your first expense to see your dashboard.")
        return
    df["expense_date"] = pd.to_datetime(df["expense_date"])
    df["amount"] = pd.to_numeric(df["amount"])
    c1, c2, c3 = st.columns(3)
    c1.metric("Total spending", f"₹{df.amount.sum():,.2f}")
    c2.metric("Transactions", len(df))
    c3.metric("Average expense", f"₹{df.amount.mean():,.2f}")
    st.subheader("Spending by category")
    category_df = df.groupby("category", as_index=False)["amount"].sum()
    st.plotly_chart(px.pie(category_df, names="category", values="amount", hole=.4), use_container_width=True)
    st.subheader("Daily spending")
    daily = df.groupby("expense_date", as_index=False)["amount"].sum()
    st.plotly_chart(px.line(daily, x="expense_date", y="amount", markers=True), use_container_width=True)
    st.subheader("Recent transactions")
    st.dataframe(df.head(10), use_container_width=True, hide_index=True)
