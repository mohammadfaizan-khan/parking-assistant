from fastapi import FastAPI

from app.api.routes import router
from app.database.database import (
    create_tables,
    insert_default_data
)

app = FastAPI()

create_tables()
insert_default_data()

app.include_router(router)


@app.get("/")
def home():

    return {
        "message": "Parking RAG Chatbot Running"
    }