import time

from app.chatbot.chatbot import ask_chatbot


queries = [
    "What are parking charges?",
    "Where is parking located?",
    "What are working hours?"
]


for query in queries:

    start = time.time()

    response = ask_chatbot(query)

    end = time.time()

    print("Query:", query)
    print("Latency:", round(end - start, 2), "seconds")
    print("Response:", response["response"])
