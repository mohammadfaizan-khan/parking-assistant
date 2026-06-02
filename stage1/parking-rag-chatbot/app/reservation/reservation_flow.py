from app.reservation.reservation import save_reservation

reservation_sessions = {}


def start_reservation(user_id):

    reservation_sessions[user_id] = {
        "step": 1,
        "data": {}
    }

    return "Please enter your full name."


def handle_reservation(user_id, message):

    session = reservation_sessions[user_id]

    step = session["step"]

    if step == 1:

        session["data"]["name"] = message
        session["step"] = 2

        return "Please enter your vehicle number."

    elif step == 2:

        session["data"]["vehicle_number"] = message
        session["step"] = 3

        return "Please enter reservation date."

    elif step == 3:

        session["data"]["reservation_date"] = message
        session["step"] = 4

        return "Please enter reservation time."

    elif step == 4:

        session["data"]["reservation_time"] = message

        final_data = session["data"]

        # SAVE TO DATABASE
        save_reservation(final_data)

        del reservation_sessions[user_id]

        return (
            "Reservation completed successfully.\n\n"
            f"Name: {final_data['name']}\n"
            f"Vehicle Number: {final_data['vehicle_number']}\n"
            f"Date: {final_data['reservation_date']}\n"
            f"Time: {final_data['reservation_time']}"
        )