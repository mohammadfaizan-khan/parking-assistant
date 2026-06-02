import os
import time

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from app.rag.retriever import get_retriever
from app.guardrails.filters import validate_query

from app.reservation.reservation_flow import (
    start_reservation,
    handle_reservation,
    reservation_sessions
)

from app.reservation.reservation import (
    get_latest_reservation
)

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant"
)


def ask_chatbot(query, user_id="default_user"):

    try:

        query_lower = query.lower()

        # Guard Rails
        if not validate_query(query):

            return {
                "response": "Blocked for security reasons.",
                "latency": 0
            }

        # Start Reservation
        if "reserve" in query_lower or "booking" in query_lower:

            response = start_reservation(user_id)

            return {
                "response": response,
                "latency": 0
            }

        # Reservation Flow
        if user_id in reservation_sessions:

            response = handle_reservation(user_id, query)

            return {
                "response": response,
                "latency": 0
            }

        # Check Reservation Status
        if (
            "my reservation" in query_lower
            or "reservation status" in query_lower
        ):

            reservation = get_latest_reservation()

            if reservation:

                return {
                    "response":
                        f"📅 Your Latest Reservation:\n\n"
                        f"Name: {reservation[0]}\n"
                        f"Vehicle: {reservation[1]}\n"
                        f"Date: {reservation[2]}\n"
                        f"Time: {reservation[3]}\n"
                        f"Status: {reservation[4]}",
                    "latency": 0
                }

            else:

                return {
                    "response": "No reservation found.",
                    "latency": 0
                }
    
        # RAG SYSTEM
        start_time = time.time()

        retriever = get_retriever()

        docs = retriever.invoke(query)

        context = "\n".join([
            doc.page_content for doc in docs
        ])

        prompt = f"""
        You are a Parking Reservation Assistant.

        Use ONLY provided context.

        Context:
        {context}

        Question:
        {query}
        """

        response = llm.invoke(prompt)

        end_time = time.time()

        latency = round(end_time - start_time, 2)

        return {
            "response": response.content,
            "latency": latency
        }

    except Exception as e:

        return {
            "response": f"Internal Error: {str(e)}",
            "latency": 0
        }