import streamlit as st
import json
import pyperclip

# Load replies from JSON
@st.cache_data
def load_replies():
    with open("replies.json", "r") as f:
        return json.load(f)

reply_data = load_replies()

st.title("📧 Email Reply Generator")


category = st.selectbox("Select Category", list(reply_data.keys()))
subcategory = st.selectbox("Select Sub Category", list(reply_data[category].keys()))
reply = reply_data[category][subcategory]

st.text_area("Generated Reply", reply, height=200)

if st.button('📋 Copy Generated Reply'):
    pyperclip.copy(reply)
    st.success('Reply copied to clipboard!')
