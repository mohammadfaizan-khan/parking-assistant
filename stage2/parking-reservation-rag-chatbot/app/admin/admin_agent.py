import sqlite3

DATABASE_NAME = "app/database/parking.db"


def get_pending_reservations():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM reservations
        WHERE status='PENDING'
        """
    )

    reservations = cursor.fetchall()

    conn.close()

    return reservations


def approve_reservation(reservation_id):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE reservations
        SET status='APPROVED'
        WHERE id=?
        """,
        (reservation_id,)
    )

    conn.commit()

    conn.close()

    return True


def reject_reservation(reservation_id):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE reservations
        SET status='REJECTED'
        WHERE id=?
        """,
        (reservation_id,)
    )

    conn.commit()

    conn.close()

    return True