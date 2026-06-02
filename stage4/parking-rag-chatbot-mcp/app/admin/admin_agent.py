import sqlite3

from app.mcp.file_writer import write_reservation_to_file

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

    # Get reservation details first
    cursor.execute(
        """
        SELECT
        id,
        name,
        vehicle_number,
        reservation_date,
        reservation_time,
        status
        FROM reservations
        WHERE id=?
        """,
        (reservation_id,)
    )

    reservation = cursor.fetchone()

    # Reservation not found
    if reservation is None:

        conn.close()

        return False

    # Update reservation status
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

    # Write approved reservation to file
    write_reservation_to_file(
        reservation[1],  # name
        reservation[2],  # vehicle number
        reservation[3],  # reservation date
        reservation[4]   # reservation time
    )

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