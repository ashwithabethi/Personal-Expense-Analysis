
import streamlit as st

from database import init_db
from expense import add_expense, get_expenses, delete_expense
from analysis import show_dashboard
from budget import budget_page
from reports import reports_page


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Personal Expense Analysis",
    page_icon="💰",
    layout="wide"
)


# ==========================================
# PROFESSIONAL DASHBOARD DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #0B1220;
    color: #F8FAFC;
}

h1, h2, h3 {
    color: #F8FAFC !important;
    font-weight: 700;
}

section[data-testid="stSidebar"] {
    background: #111C2E;
    border-right: 1px solid #26364D;
}

div[data-testid="stMetric"] {
    background: #172338;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #26364D;
}

div[data-testid="stMetricValue"] {
    color: #2DD4BF !important;
}

div[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background: #0D9488;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #0F766E;
    color: white;
}

.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: #172338;
    color: white;
    border-radius: 8px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #26364D;
    border-radius: 10px;
}

hr {
    border-color: #26364D;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# DATABASE CONNECTION
# ==========================================

try:
    init_db()

except Exception as e:

    st.error(
        "Database connection failed. "
        "Please check whether MySQL is running "
        "and your .env settings are correct."
    )

    st.code(str(e))
    st.stop()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("💰 Expense Analyzer")

st.sidebar.write("Personal Expense Management System")

page = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard",
        "Add Expense",
        "Transaction History",
        "Budget Management",
        "Reports"
    ]
)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    show_dashboard()


# ==========================================
# ADD EXPENSE
# ==========================================

elif page == "Add Expense":

    st.title("➕ Add a New Expense")

    st.write(
        "Enter your daily expense details below."
    )

    st.divider()

    with st.form("expense_form", clear_on_submit=True):

        st.subheader("Expense Information")

        date = st.date_input(
            "Expense Date"
        )

        category = st.selectbox(
            "Expense Category",
            [
                "Food",
                "Groceries",
                "Transportation",
                "Shopping",
                "Education",
                "Entertainment",
                "Healthcare",
                "Bills",
                "Rent",
                "Personal Care",
                "Travel",
                "Mobile Recharge",
                "Subscriptions",
                "Gifts",
                "Household",
                "Other"
            ]
        )

        description = st.text_input(
            "Description",
            placeholder="Example: Breakfast, Bus ticket, Books"
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            value=100.0,
            step=10.0
        )

        payment = st.selectbox(
            "Payment Method",
            [
                "Cash",
                "UPI",
                "Google Pay",
                "PhonePe",
                "Paytm",
                "Debit Card",
                "Credit Card",
                "Net Banking",
                "Other"
            ]
        )

        submitted = st.form_submit_button(
            "💾 Save Expense",
            use_container_width=True
        )

        if submitted:

            if not description.strip():

                st.warning(
                    "Please enter an expense description."
                )

            elif amount <= 0:

                st.warning(
                    "Please enter a valid expense amount."
                )

            else:

                try:

                    add_expense(
                        date,
                        category,
                        amount,
                        description.strip(),
                        payment
                    )

                    st.success(
                        "Expense saved successfully!"
                    )

                    st.rerun()

                except Exception as e:

                    st.error(
                        "Unable to save expense."
                    )

                    st.code(str(e))


# ==========================================
# TRANSACTION HISTORY
# ==========================================

elif page == "Transaction History":

    st.title("📋 Transaction History")

    st.write(
        "View and manage all your recorded expenses."
    )

    st.divider()

    try:

        df = get_expenses()

        if df.empty:

            st.info(
                "No expenses recorded yet. "
                "Go to Add Expense to enter your first transaction."
            )

        else:

            st.subheader("All Transactions")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            st.subheader("Delete Transaction")

            ids = df["id"].tolist()

            selected = st.selectbox(
                "Select an expense ID to delete",
                ids
            )

            if st.button("🗑️ Delete Selected Expense"):

                delete_expense(int(selected))

                st.success(
                    "Expense deleted successfully!"
                )

                st.rerun()

    except Exception as e:

        st.error(
            "Unable to load transaction history."
        )

        st.code(str(e))


# ==========================================
# BUDGET MANAGEMENT
# ==========================================

elif page == "Budget Management":

    budget_page()


# ==========================================
# REPORTS
# ==========================================

elif page == "Reports":

    reports_page()


# ==========================================
# FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "Personal Expense Analysis"
)

st.sidebar.caption(
    "Developed using Python, Streamlit and MySQL"
)
