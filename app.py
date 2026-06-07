import streamlit as st

from models.sql_generator import generate_sql
from models.query_validator import validate
from utils.db_connection import execute_query

st.set_page_config(
    page_title="NLP SQL Analyzer",
    layout="wide"
)

st.title("NLP SQL Analyzer")

question = st.text_input(
    "Ask your question"
)

if st.button("Generate SQL"):

    sql = generate_sql(question)

    st.subheader("Generated SQL")

    st.code(sql)

    if validate(sql):

        try:

            result = execute_query(sql)

            st.subheader("Query Result")

            st.dataframe(result)

        except Exception as e:

            st.error(str(e))

    else:

        st.error(
            "Invalid SQL Query"
        )