from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.checkpoint.memory import MemorySaver
from app.graph.state import ParkingState
from app.graph.nodes import (
    guardrails_node, intent_router_node, rag_node,
    reservation_node, human_approval_node, mcp_writer_node, status_node,
)
import sqlite3

def build_graph():
    builder = StateGraph(ParkingState)

    builder.add_node("guardrails", guardrails_node)
    builder.add_node("intent_router", intent_router_node)
    builder.add_node("rag", rag_node)
    builder.add_node("reservation", reservation_node)
    builder.add_node("human_approval", human_approval_node)
    builder.add_node("mcp_writer", mcp_writer_node)
    builder.add_node("status", status_node)

    builder.set_entry_point("guardrails")

    builder.add_conditional_edges(
        "guardrails",
        lambda s: END if not s.get("is_safe") else "intent_router"
    )
    builder.add_conditional_edges(
        "intent_router",
        lambda s: s.get("intent", "info"),
        {"info": "rag", "reserve": "reservation", "status": "status"}
    )
    builder.add_conditional_edges(
        "reservation",
        lambda s: "human_approval" if s.get("reservation_step", 0) >= 5 else END
    )
    builder.add_conditional_edges(
        "human_approval",
        lambda s: "mcp_writer" if s.get("admin_decision") == "approved" else END
    )

    builder.add_edge("rag", END)
    builder.add_edge("mcp_writer", END)
    builder.add_edge("status", END)

    # Use a raw sqlite3 connection instead of from_conn_string()
    import os
    os.makedirs("app/database", exist_ok=True)
    conn = sqlite3.connect("app/database/langgraph.db", check_same_thread=False)
    checkpointer = SqliteSaver(conn)

    return builder.compile(
        checkpointer=checkpointer,
        interrupt_before=["human_approval"]
    )