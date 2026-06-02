from app.reservation.reservation import (
    save_reservation,
    get_latest_reservation
)


def test_save_reservation():

    sample_data = {
        "name": "Test User",
        "vehicle_number": "TEST123",
        "reservation_date": "18 May 2026",
        "reservation_time": "10:00 AM"
    }

    result = save_reservation(sample_data)

    assert result is True


def test_get_latest_reservation():

    reservation = get_latest_reservation()

    assert reservation is not None