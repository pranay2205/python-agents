import os
from uuid import uuid4

import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()
API_URL = os.getenv("CHAT_API_URL", "http://127.0.0.1:8000/api/chat")

st.set_page_config(page_title="Math Assistant", page_icon="💬", layout="wide")


def new_chat():
    session_id = str(uuid4())
    st.session_state.chats[session_id] = {"title": "New chat", "messages": []}
    st.session_state.chat_order.insert(0, session_id)
    st.session_state.active_chat = session_id


if "chats" not in st.session_state:
    st.session_state.chats = {}
    st.session_state.chat_order = []
    new_chat()

with st.sidebar:
    st.title("💬 Conversations")
    st.button("＋ New chat", type="primary", use_container_width=True, on_click=new_chat)
    st.divider()
    st.caption("CHAT HISTORY")

    for session_id in st.session_state.chat_order:
        chat = st.session_state.chats[session_id]
        if st.button(
            chat["title"],
            key=f"chat_{session_id}",
            type="primary" if session_id == st.session_state.active_chat else "secondary",
            use_container_width=True,
        ):
            st.session_state.active_chat = session_id
            st.rerun()

    st.divider()
    st.caption("History is kept for this browser session.")

session_id = st.session_state.active_chat
chat = st.session_state.chats[session_id]

st.title("Math Assistant")
st.caption("Ask a question, work through a calculation, or continue a conversation.")
st.divider()

if not chat["messages"]:
    st.info("Start a conversation below. Your chats appear in the sidebar.")

for message in chat["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Send a message"):
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        with st.spinner("Thinking..."):
            response = requests.post(
                API_URL,
                headers={"X-Session-ID": session_id},
                json={"message": prompt},
                timeout=120,
            )
            response.raise_for_status()
            reply = response.json()["reply"]
    except (requests.RequestException, ValueError, KeyError) as exc:
        st.error(f"Could not get a reply from the API: {exc}")
    else:
        chat["messages"].extend(
            [{"role": "user", "content": prompt}, {"role": "assistant", "content": reply}]
        )
        if len(chat["messages"]) == 2:
            title = " ".join(prompt.split())
            chat["title"] = title[:35] + ("…" if len(title) > 35 else "")
        st.session_state.chat_order.remove(session_id)
        st.session_state.chat_order.insert(0, session_id)
        st.rerun()
