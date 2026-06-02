from app.chatbot.chatbot import ask_chatbot


def test_chatbot_response_exists():

    response = ask_chatbot(
        "What are parking charges?"
    )

    assert "response" in response


def test_chatbot_latency_exists():

    response = ask_chatbot(
        "What are working hours?"
    )

    assert "latency" in response