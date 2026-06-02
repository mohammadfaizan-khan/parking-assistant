def test_dummy_chatbot_response():

    response = {
        "response": "Parking charges available",
        "latency": 1.2
    }

    assert "response" in response


def test_dummy_chatbot_latency():

    response = {
        "response": "Working hours available",
        "latency": 1.0
    }

    assert response["latency"] >= 0