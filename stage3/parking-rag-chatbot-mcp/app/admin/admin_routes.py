from fastapi import APIRouter

from app.admin.admin_agent import (
    get_pending_reservations,
    approve_reservation,
    reject_reservation
)

router = APIRouter(prefix="/admin")

# Secret key for admin access
ADMIN_SECRET = "epam123"


@router.get("/pending")
def pending_reservations(secret: str):

    # Security Check
    if secret != ADMIN_SECRET:

        return {
            "error": "Unauthorized Access"
        }

    reservations = get_pending_reservations()

    return {
        "pending_reservations": reservations
    }


@router.post("/approve/{reservation_id}")
def approve(reservation_id: int, secret: str):

    # Security Check
    if secret != ADMIN_SECRET:

        return {
            "error": "Unauthorized Access"
        }

    result = approve_reservation(reservation_id)

    if result:

        return {
            "message": "Reservation Approved"
        }

    return {
        "message": "Reservation Not Found"
    }


@router.post("/reject/{reservation_id}")
def reject(reservation_id: int, secret: str):

    # Security Check
    if secret != ADMIN_SECRET:

        return {
            "error": "Unauthorized Access"
        }

    result = reject_reservation(reservation_id)

    if result:

        return {
            "message": "Reservation Rejected"
        }

    return {
        "message": "Reservation Not Found"
    }