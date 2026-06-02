import streamlit as st
import requests

st.set_page_config(
    page_title="Parking Chatbot",
    page_icon="",
    layout="centered"
)

st.title("Parking Reservation Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])

    else:
        st.chat_message("assistant").write(msg["content"])

# Chat Input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Store User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    st.chat_message("user").write(user_input)

    with st.spinner("Fetching information..."):

        try:

            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={
                    "message": user_input
                },
                timeout=120
            )

            # Convert JSON safely
            result = response.json()

            bot_response = result.get(
                "response",
                "No response received"
            )

        except Exception as e:

            bot_response = f"Error: {str(e)}"

    # Store Bot Response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": bot_response
        }
    )

    st.chat_message("assistant").write(bot_response)