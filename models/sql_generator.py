import re

def generate_sql(query):

    query = query.lower()

    if ("all employees" in query or
        "show employees" in query or
        "employees dataset" in query or
        "show employee data" in query):

        return "SELECT * FROM employees"

    elif "count employees" in query:
        return """
        SELECT COUNT(*) AS Total_Employees
        FROM employees
        """

    elif "highest salary" in query:
        return """
        SELECT MAX(salary) AS Highest_Salary
        FROM employees
        """

    elif "lowest salary" in query:
        return """
        SELECT MIN(salary) AS Lowest_Salary
        FROM employees
        """

    elif "average salary" in query:
        return """
        SELECT AVG(salary) AS Average_Salary
        FROM employees
        """

    elif "it employees" in query:
        return """
        SELECT *
        FROM employees
        WHERE department='IT'
        """

    elif "salary greater than" in query:

        match = re.search(
            r"salary greater than (\d+)",
            query
        )

        if match:

            amount = match.group(1)

            return f"""
            SELECT *
            FROM employees
            WHERE salary > {amount}
            """

    return None