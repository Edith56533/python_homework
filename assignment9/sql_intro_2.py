# Task 5: Read Data into a DataFrame
import sqlite3
import pandas as pd

conn = None

try:
    conn = sqlite3.connect("../db/lesson.db")

    sql_statement = """
        SELECT
            li.line_item_id,
            li.quantity,
            p.product_id,
            p.product_name,
            p.price
        FROM line_items AS li
        JOIN products AS p
            ON li.product_id = p.product_id
    """

    df = pd.read_sql_query(sql_statement, conn)

    # Display the original query results.
    print("First five rows:")
    print(df.head())

    # Calculate the total price for each order line.
    df["total"] = df["quantity"] * df["price"]

    print("\nFirst five rows with totals:")
    print(df.head())

    # Summarize the order lines for each product.
    summary = df.groupby("product_id", as_index=False).agg({
        "line_item_id": "count",
        "total": "sum",
        "product_name": "first"
    })

    print("\nFirst five rows of the product summary:")
    print(summary.head())

    # Sort products alphabetically.
    summary = summary.sort_values("product_name")

    # Save the summary in the current assignment9 directory.
    summary.to_csv("order_summary.csv", index=False)
    print("\nSaved order_summary.csv")

except (sqlite3.Error, pd.errors.DatabaseError) as error:
    print(f"Database error: {error}")

finally:
    if conn is not None:
        conn.close()