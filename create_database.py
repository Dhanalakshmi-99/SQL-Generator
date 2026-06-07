import sqlite3
import pandas as pd

conn = sqlite3.connect("database/company.db")

employees = pd.read_csv("database/employees.csv")

employees.to_sql(
    "employees",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database Created Successfully")