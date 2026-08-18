import sqlite3


DATABASE_NAME = "database/train_booking.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    with open("database/schema.sql", "r") as file:
        schema = file.read()

    connection.executescript(schema)

    connection.commit()
    connection.close()

    print("Database initialized successfully.")


if __name__ == "__main__":
    initialize_database()