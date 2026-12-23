# Personal Expense Analysis System

A beginner-friendly expense tracker built with Python, Streamlit, MySQL, Pandas and Plotly.

## Features
- Add and view expenses
- Delete an incorrect transaction
- Dashboard with total, average and transaction count
- Category pie chart and daily spending line chart
- Monthly budget tracking
- Download transaction history as CSV

## Requirements
- Windows 10/11
- Python 3.10 or newer
- MySQL Server running locally
- VS Code

## Setup (Windows / VS Code)

1. Extract this ZIP file.
2. Open the extracted `Personal_Expense_Analysis` folder in VS Code.
3. Open the VS Code terminal and choose **Git Bash** or **Command Prompt**.
4. Create a virtual environment:

   ```bash
   py -m venv venv
   ```

5. Activate it in Git Bash:

   ```bash
   source venv/Scripts/activate
   ```

   In Command Prompt use `venv\\Scripts\\activate`.

6. Install packages:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Create the database:
   - Open MySQL Workbench and connect to your local MySQL connection.
   - Open `database/schema.sql`.
   - Click the lightning bolt (Execute).
   - Confirm that `personal_expense_db` appears under Schemas.

8. Configure the connection:
   - Copy `.env.example` and rename the copy to `.env`.
   - Open `.env`.
   - Replace `YOUR_MYSQL_ROOT_PASSWORD` with your actual MySQL password.
   - Save the file. Do not share `.env` or your password.

9. Run the app from the project folder:

   ```bash
   streamlit run app.py
   ```

10. Streamlit should open the app in your browser. If it does not, open the local URL printed in the terminal (usually `http://localhost:8501`).

## Important MySQL note
`SHOW DATABASES;` and other SQL statements must be entered in MySQL Workbench's SQL Editor or the MySQL client, not directly into the Git Bash terminal. If `mysql --version` says command not found but MySQL Workbench connects successfully, you can still use this project through the Python MySQL connector.

## Troubleshooting
- **Access denied:** check `DB_USER` and `DB_PASSWORD` in `.env`.
- **Can't connect to MySQL:** start the MySQL service and verify the port in `.env` (default 3306).
- **No module named ...:** activate `venv`, then run `pip install -r requirements.txt`.
- **Database does not exist:** execute `database/schema.sql` in Workbench.
- **Port 8501 busy:** run `streamlit run app.py --server.port 8502`.

## Suggested project explanation
The application stores each transaction in MySQL. Python retrieves the records, Pandas calculates totals and groups expenses, and Plotly displays charts. Streamlit provides the user interface.
