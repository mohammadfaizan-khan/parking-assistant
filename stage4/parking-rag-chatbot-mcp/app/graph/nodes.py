import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from app.guardrails.filters import validate_query
from app.rag.retriever import get_retriever
from app.reservation.reservation import save_reservation, get_latest_reservation
from app.mcp.file_writer import write_reservation_to_file

load_dotenv()
llm = ChatGroq(groq_api_key=os.getenv("GROQ_API_KEY"), model_name="llama-3.1-8b-instant")


def guardrails_node(state: dict) -> dict:
    safe = validate_query(state["user_message"])
    if not safe:
        return {"is_safe": False, "response": "Blocked for security reasons.", "is_complete": True}
    return {"is_safe": True}


def intent_router_node(state: dict) -> dict:
    msg = state["user_message"].lower()
    if "reserve" in msg or "booking" in msg:
        return {"intent": "reserve"}
    elif "my reservation" in msg or "reservation status" in msg:
        return {"intent": "status"}
    return {"intent": "info"}


def rag_node(state: dict) -> dict:
    retriever = get_retriever()
    docs = retriever.invoke(state["user_message"])
    context = "\n".join(d.page_content for d in docs)
    prompt = f"You are a Parking Reservation Assistant. Use ONLY the context below.\nContext:\n{context}\nQuestion:\n{state['user_message']}"
    response = llm.invoke(prompt)
    return {"response": response.content, "is_complete": True}


def reservation_node(state: dict) -> dict:
    step = state.get("reservation_step", 0)
    msg = state["user_message"]

    if step == 0:
        return {"reservation_step": 1, "response": "Please enter your full name."}
    elif step == 1:
        return {"name": msg, "reservation_step": 2, "response": "Please enter your vehicle number."}
    elif step == 2:
        return {"vehicle_number": msg, "reservation_step": 3, "response": "Please enter reservation date (e.g. 2025-07-01)."}
    elif step == 3:
        return {"reservation_date": msg, "reservation_step": 4, "response": "Please enter reservation time (e.g. 10:00 AM)."}
    elif step == 4:
        save_reservation({
            "name": state.get("name"),
            "vehicle_number": state.get("vehicle_number"),
            "reservation_date": state.get("reservation_date"),
            "reservation_time": msg,
        })
        return {
            "reservation_time": msg,
            "reservation_step": 5,
            "response": "✅ Details collected. Waiting for administrator approval.",
        }
    return {"response": "Reservation flow error.", "is_complete": True}


def human_approval_node(state: dict) -> dict:
    from langgraph.types import interrupt
    decision = state.get("admin_decision")
    if decision == "approved":
        return {"response": "✅ Your reservation has been approved!"}
    elif decision == "rejected":
        return {"response": "❌ Your reservation was rejected by the administrator.", "is_complete": True}
    interrupt("Waiting for admin decision")
    return {}


def mcp_writer_node(state: dict) -> dict:
    write_reservation_to_file(
        state.get("name", ""),
        state.get("vehicle_number", ""),
        state.get("reservation_date", ""),
        state.get("reservation_time", ""),
    )
    return {"response": "✅ Reservation confirmed and saved to file.", "is_complete": True}


def status_node(state: dict) -> dict:
    res = get_latest_reservation()
    if res:
        return {
            "response": f"📅 Latest Reservation:\nName: {res[0]}\nVehicle: {res[1]}\nDate: {res[2]}\nTime: {res[3]}\nStatus: {res[4]}",
            "is_complete": True,
        }
    return {"response": "No reservation found.", "is_complete": True}