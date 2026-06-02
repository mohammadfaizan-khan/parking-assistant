from fastapi import APIRouter

from app.admin.admin_agent import (
    get_pending_reservations,
    approve_reservation,
    reject_reservation
)

router = APIRouter(prefix="/admin")


@router.get("/pending")

def pending_reservations():

    reservations = get_pending_reservations()

    return {
        "pending_reservations": reservations
    }


@router.post("/approve/{reservation_id}")

def approve(reservation_id: int):

    approve_reservation(reservation_id)

    return {
        "message": "Reservation Approved"
    }


@router.post("/reject/{reservation_id}")

def reject(reservation_id: int):

    reject_reservation(reservation_id)

    return {
        "message": "Reservation Rejected"
    }