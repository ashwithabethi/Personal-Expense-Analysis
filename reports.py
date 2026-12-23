import streamlit as st
from expense import get_expenses

def reports_page():
    st.title("📄 Expense Reports")
    df = get_expenses()
    if df.empty:
        st.info("No data available to export.")
        return
    st.dataframe(df, use_container_width=True, hide_index=True)
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV report", csv, "expense_report.csv", "text/csv")
