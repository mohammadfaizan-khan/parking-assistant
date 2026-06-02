from fastapi import APIRouter
from pydantic import BaseModel
from app.graph.graph import build_graph

router = APIRouter()
graph = build_graph()


class ChatRequest(BaseModel):
    message: str
    user_id: str = "default_user"


@router.post("/chat")
def chat(request: ChatRequest):
    config = {"configurable": {"thread_id": request.user_id}}
    try:
        result = graph.invoke(
            {
                "user_message": request.message,
                "user_id": request.user_id,
                "is_safe": True,
                "reservation_step": 0,
                "is_complete": False,
            },
            config=config,
        )
        return {"response": result.get("response", "No response"), "latency": 0}
    except Exception as e:
        return {"response": f"Error: {str(e)}", "latency": 0}