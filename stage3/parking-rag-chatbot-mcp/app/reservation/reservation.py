import sqlite3

DATABASE_NAME = "app/database/parking.db"


def save_reservation(data):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO reservations
        (
            name,
            vehicle_number,
            reservation_date,
            reservation_time,
            status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            data["name"],
            data["vehicle_number"],
            data["reservation_date"],
            data["reservation_time"],
            "PENDING"
        )
    )

    conn.commit()

    conn.close()

    return True


def get_latest_reservation():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
        name,
        vehicle_number,
        reservation_date,
        reservation_time,
        status
        FROM reservations
        ORDER BY id DESC
        LIMIT 1
        """
    )

    result = cursor.fetchone()

    conn.close()

    return result