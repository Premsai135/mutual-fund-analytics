
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("bluestock_mf.db")

# Read SQL queries
with open("sql/queries.sql", "r", encoding="utf-8") as file:
    sql_content = file.read()

# Split individual queries
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print("TESTING SQL QUERIES\n")

for number, query in enumerate(queries, start=1):
    try:
        result = pd.read_sql_query(query, conn)

        print(f"\nQUERY {number}")
        print("-" * 50)
        print(result.head(10).to_string(index=False))
        print("Rows returned:", len(result))

    except Exception as error:
        print(f"\nQUERY {number} FAILED")
        print(error)

conn.close()

print("\nSQL QUERY TESTING COMPLETED!")
