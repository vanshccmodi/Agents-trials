import streamlit as st
import requests
import os

# 🔥 Handle both local (.env) and production (Streamlit secrets)
if "API_URL" in st.secrets:
    API_URL = st.secrets["API_URL"]
else:
    API_URL = os.getenv("API_URL")

st.set_page_config(page_title="Frostbyte AI Agent", page_icon="🤖")

st.title("🤖 Frostbyte AI Agent")

# 🔥 Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 🔥 Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 🔥 User input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # 🔥 Call API
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"message": user_input},
                    timeout=30  # 🔥 prevent hanging
                )

                # Handle bad responses
                if response.status_code != 200:
                    st.error(f"API Error: {response.status_code}")
                else:
                    data = response.json()
                    reply = data.get("reply", "No response from agent")

                    st.write(reply)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": reply
                    })

            except requests.exceptions.Timeout:
                st.error("Request timed out. Please try again.")

            except Exception as e:
                st.error(f"Error: {e}")