import streamlit as st
import requests

API_URL = "http://backend:8000"  # gọi service backend trong cùng docker network

st.title("Chat History UI")

# Hiển thị danh sách messages
if st.button("Load Messages"):
    res = requests.get(f"{API_URL}/messages")
    if res.status_code == 200:
        messages = res.json()
        for msg in messages:
            st.write(f"#{msg['id']} - [{msg['session_id']}] {msg['message']}")
    else:
        st.error("Failed to load messages")

# Thêm message mới
st.subheader("Add Message")
session_id = st.text_input("Session ID")
message = st.text_area("Message")
if st.button("Send"):
    res = requests.post(f"{API_URL}/messages", json={"session_id": session_id, "message": message})
    if res.status_code == 200:
        st.success("Message added!")
    else:
        st.error("Failed to add message")
