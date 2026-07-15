import streamlit as st
import requests

st.set_page_config(
    page_title="College Information Assistant",
    page_icon="🎓"
)

st.title("🎓 College Information Assistant")

st.write("Ask any question about the college.")

if "chat" not in st.session_state:
    st.session_state.chat = []

question = st.text_input("Enter your question")

if st.button("Send"):

    if question != "":

        try:

            response = requests.post(
                "http://127.0.0.1:5000/chat",
                json={"message": question}
            )

            answer = response.json()["response"]

        except Exception:

            answer = "Backend is not running."

        st.session_state.chat.append(("You", question))
        st.session_state.chat.append(("Assistant", answer))


for sender, message in st.session_state.chat:

    if sender == "You":
        st.chat_message("user").write(message)

    else:
        st.chat_message("assistant").write(message)
