import sqlite3
import pandas as pd

def execute_query(sql):

    conn = sqlite3.connect(
        "database/company.db"
    )

    result = pd.read_sql_query(
        sql,
        conn
    )

    conn.close()

    return result