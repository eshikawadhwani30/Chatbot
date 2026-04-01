import os
from dotenv import load_dotenv
import streamlit as st
import google.generativeai as genai

# -------------------------------
# 1. Load API Key
# -------------------------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# -------------------------------
# 2. Load Gemini Model
# -------------------------------
model = genai.GenerativeModel("gemini-flash-latest")

# -------------------------------
# 3. Page Config
# -------------------------------
st.set_page_config(page_title="Chatbot", page_icon="🤖")
st.title("Your Personal Chatbot")
st.write("Ask me anything!")

# -------------------------------
# 4. Session State (Chat History)
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------
# 5. Display Previous Messages
# -------------------------------
for message in st.session_state.messages:
    st.chat_message(message["role"]).markdown(message["content"])

# -------------------------------
# 6. User Input
# -------------------------------
user_input = st.chat_input("Type your message here...")

# -------------------------------
# 7. Handle User Message
# -------------------------------
if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # -------------------------------
    # 8. Generate AI Response
    # -------------------------------
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Build history for Gemini
                history = [
                    {
                        "role": m["role"],
                        "parts": [m["content"]]
                    }
                    for m in st.session_state.messages[:-1]
                ]

                chat = model.start_chat(history=history)

                response = chat.send_message(user_input)
                ai_message = response.text

                # -------------------------------
                # 9. Display & Save Response
                # -------------------------------
                st.markdown(ai_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_message
                })

            except Exception as e:
                st.error(f"Error: {str(e)}")








