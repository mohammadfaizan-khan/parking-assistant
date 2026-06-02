from fastapi import APIRouter
from app.admin.admin_agent import get_pending_reservations, approve_reservation, reject_reservation
from app.graph.graph import build_graph

router = APIRouter(prefix="/admin")
ADMIN_SECRET = "epam123"
graph = build_graph()


@router.get("/pending")
def pending_reservations(secret: str):
    if secret != ADMIN_SECRET:
        return {"error": "Unauthorized Access"}
    return {"pending_reservations": get_pending_reservations()}


@router.post("/approve/{reservation_id}")
def approve(reservation_id: int, secret: str, thread_id: str = "default_user"):
    if secret != ADMIN_SECRET:
        return {"error": "Unauthorized Access"}
    approve_reservation(reservation_id)
    # Resume the paused LangGraph
    config = {"configurable": {"thread_id": thread_id}}
    graph.update_state(config, {"admin_decision": "approved"})
    result = graph.invoke(None, config=config)
    return {"message": "Reservation Approved", "response": result.get("response", "")}


@router.post("/reject/{reservation_id}")
def reject(reservation_id: int, secret: str, thread_id: str = "default_user"):
    if secret != ADMIN_SECRET:
        return {"error": "Unauthorized Access"}
    reject_reservation(reservation_id)
    config = {"configurable": {"thread_id": thread_id}}
    graph.update_state(config, {"admin_decision": "rejected"})
    result = graph.invoke(None, config=config)
    return {"message": "Reservation Rejected", "response": result.get("response", "")}