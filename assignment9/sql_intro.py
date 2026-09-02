import sqlite3


# Task 3: Functions to Populate Tables
def add_publisher(cursor, name):
    try:
        cursor.execute(
            "SELECT publisher_id FROM publishers WHERE name = ?",
            (name,)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"Publisher already exists: {name}")
            return

        cursor.execute(
            "INSERT INTO publishers (name) VALUES (?)",
            (name,)
        )
        print(f"Publisher added: {name}")

    except sqlite3.Error as error:
        print(f"Could not add publisher {name}: {error}")

def add_magazine(cursor, name, publisher_name):
    try:
        cursor.execute(
            "SELECT magazine_id FROM magazines WHERE name = ?",
            (name,)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"Magazine already exists: {name}")
            return

        cursor.execute(
            "SELECT publisher_id FROM publishers WHERE name = ?",
            (publisher_name,)
        )
        results = cursor.fetchall()

        if len(results) == 0:
            print(f"Publisher not found: {publisher_name}")
            return

        publisher_id = results[0][0]

        cursor.execute(
            "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
            (name, publisher_id)
        )
        print(f"Magazine added: {name}")

    except sqlite3.Error as error:
        print(f"Could not add magazine {name}: {error}")


def add_subscriber(cursor, name, address):
    try:
        cursor.execute(
            """
            SELECT subscriber_id FROM subscribers
            WHERE name = ? AND address = ?
            """,
            (name, address)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"Subscriber already exists: {name}, {address}")
            return

        cursor.execute(
            "INSERT INTO subscribers (name, address) VALUES (?, ?)",
            (name, address)
        )
        print(f"Subscriber added: {name}, {address}")

    except sqlite3.Error as error:
        print(f"Could not add subscriber {name}: {error}")


def add_subscription(cursor, subscriber_name, address,
                     magazine_name, expiration_date):
    try:
        # Find the subscriber using BOTH name and address.
        cursor.execute(
            """
            SELECT subscriber_id FROM subscribers
            WHERE name = ? AND address = ?
            """,
            (subscriber_name, address)
        )
        results = cursor.fetchall()

        if len(results) == 0:
            print(f"Subscriber not found: {subscriber_name}, {address}")
            return

        subscriber_id = results[0][0]

        # Find the magazine.
        cursor.execute(
            "SELECT magazine_id FROM magazines WHERE name = ?",
            (magazine_name,)
        )
        results = cursor.fetchall()

        if len(results) == 0:
            print(f"Magazine not found: {magazine_name}")
            return

        magazine_id = results[0][0]

        # Check whether this subscription already exists.
        cursor.execute(
            """
            SELECT subscription_id FROM subscriptions
            WHERE subscriber_id = ? AND magazine_id = ?
            """,
            (subscriber_id, magazine_id)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            print(
                f"Subscription already exists: {subscriber_name}, "
                f"{address}, {magazine_name}"
            )
            return

        # Add the subscription.
        cursor.execute(
            """
            INSERT INTO subscriptions
                (subscriber_id, magazine_id, expiration_date)
            VALUES (?, ?, ?)
            """,
            (subscriber_id, magazine_id, expiration_date)
        )
        print(
            f"Subscription added: {subscriber_name}, "
            f"{address}, {magazine_name}"
        )

    except sqlite3.Error as error:
        print(f"Could not add subscription: {error}")

# Task 1: Create a New SQLite Database
conn = None

try:
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys = 1")
    print("Database created and connected successfully.")

    # Task 2: Define Database Structure
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id)
                REFERENCES publishers (publisher_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            UNIQUE (name, address)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id)
                REFERENCES subscribers (subscriber_id),
            FOREIGN KEY (magazine_id)
                REFERENCES magazines (magazine_id),
            UNIQUE (subscriber_id, magazine_id)
        )
    """)
    print("Tables created successfully.")

    # Task 3: Populate Tables
    add_publisher(cursor, "Northstar Publishing")
    add_publisher(cursor, "Green Leaf Press")
    add_publisher(cursor, "Horizon Media")

    add_magazine(cursor, "Science Monthly", "Northstar Publishing")
    add_magazine(cursor, "Garden Life", "Green Leaf Press")
    add_magazine(cursor, "Travel Weekly", "Horizon Media")

    add_subscriber(cursor, "Alex Rivera", "101 Oak Street")
    add_subscriber(cursor, "Alex Rivera", "202 Pine Street")
    add_subscriber(cursor, "Jordan Lee", "303 Maple Avenue")

    add_subscription(
        cursor, "Alex Rivera", "101 Oak Street",
        "Science Monthly", "2027-09-01"
    )
    add_subscription(
        cursor, "Alex Rivera", "101 Oak Street",
        "Garden Life", "2027-09-01"
    )
    add_subscription(
        cursor, "Alex Rivera", "202 Pine Street",
        "Science Monthly", "2027-12-31"
    )
    add_subscription(
        cursor, "Jordan Lee", "303 Maple Avenue",
        "Travel Weekly", "2027-12-31"
    )

    conn.commit()

    # Task 4: Write SQL Queries

    # Query 1: Retrieve all subscriber information.
    print("\nAll subscribers:")
    cursor.execute("SELECT * FROM subscribers")
    results = cursor.fetchall()

    for row in results:
        print(row)

    # Query 2: Retrieve all magazines sorted by name.
    print("\nMagazines sorted by name:")
    cursor.execute("SELECT * FROM magazines ORDER BY name")
    results = cursor.fetchall()

    for row in results:
        print(row)

    # Query 3: Retrieve magazines for a particular publisher.
    print("\nMagazines published by Northstar Publishing:")
    cursor.execute(
        """
        SELECT m.*
        FROM magazines AS m
        JOIN publishers AS p
            ON m.publisher_id = p.publisher_id
        WHERE p.name = ?
        """,
        ("Northstar Publishing",)
    )
    results = cursor.fetchall()

    for row in results:
        print(row)

except sqlite3.Error as error:
    print(f"Database error: {error}")

finally:
    if conn is not None:
        conn.close()
        print("Database connection closed.")