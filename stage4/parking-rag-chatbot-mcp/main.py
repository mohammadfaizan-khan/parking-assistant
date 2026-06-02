from fastapi import FastAPI
from app.admin.admin_routes import router as admin_router
from app.api.routes import router
from app.database.database import create_tables, insert_default_data

app = FastAPI()

app.include_router(admin_router)
app.include_router(router)

create_tables()
insert_default_data()


@app.get("/")
def home():
    return {"message": "Parking RAG Chatbot Stage 4 Running"}


@app.get("/graph/visualize")
def visualize_graph():
    from app.graph.graph import build_graph
    g = build_graph()
    return {"mermaid": g.get_graph().draw_mermaid()}