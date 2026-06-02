from app.mcp.file_writer import write_reservation_to_file
import os


def test_file_write():

    result = write_reservation_to_file(
        "Wasim",
        "JH10",
        "18 May",
        "9 AM"
    )

    assert result is True


def test_storage_exists():

    assert os.path.exists(
        "storage/approved_reservations.txt"
    )