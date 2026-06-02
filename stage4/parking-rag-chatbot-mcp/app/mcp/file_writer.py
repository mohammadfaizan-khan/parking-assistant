from datetime import datetime
import os

FILE_PATH = "storage/approved_reservations.txt"


def write_reservation_to_file(name, vehicle, date, time):
    os.makedirs("storage", exist_ok=True)

    approval_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    entry = (
        f"{name} | "
        f"{vehicle} | "
        f"{date} {time} | "
        f"{approval_time}\n"
    )

    with open(FILE_PATH, "a", encoding="utf-8") as file:
        file.write(entry)

    return True