from app.reservation.reservation import save_reservation

def test_save_reservation():

    data = {
        "name": "MFK",
        "vehicle": "VEHICLE001"
    }

    assert save_reservation(data) == True