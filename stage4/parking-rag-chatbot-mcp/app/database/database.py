import sqlite3

DATABASE_NAME = "app/database/parking.db"


def create_tables():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS parking_slots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slot_name TEXT,
            available INTEGER,
            price INTEGER,
            working_hours TEXT
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            vehicle_number TEXT,
            reservation_date TEXT,
            reservation_time TEXT,
            status TEXT
        )
        """
    )

    conn.commit()
    conn.close()


def insert_default_data():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM parking_slots")

    count = cursor.fetchone()[0]

    if count == 0:
        cursor.execute(
            """
            INSERT INTO parking_slots
            (slot_name, available, price, working_hours)
            VALUES (?, ?, ?, ?)
            """,
            (
                "Main Parking",
                20,
                50,
                "8 AM - 10 PM"
            )
        )

    conn.commit()
    conn.close()