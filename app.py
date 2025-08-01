import streamlit as st
import json

# Load replies from JSON
@st.cache_data
def load_replies():
    with open("replies.json", "r") as f:
        return json.load(f)

reply_data = load_replies()

st.title("📧 Email Reply Generator")

# Dropdowns
category = st.selectbox("Select Category", list(reply_data.keys()))
subcategory = st.selectbox("Select Sub Category", list(reply_data[category].keys()))
reply = reply_data[category][subcategory]

# Show reply text area
st.text_area("Generated Reply", reply, height=200, key="reply_text", disabled=True)

# HTML + JS Copy Button
copy_code = f"""
    <script>
    function copyToClipboard() {{
        const text = `{reply.replace("`", "\\`")}`;  // Escape backticks
        navigator.clipboard.writeText(text).then(function() {{
            const msg = document.getElementById("copy-success");
            msg.style.display = "block";
            setTimeout(() => msg.style.display = "none", 2000);
        }});
    }}
    </script>

    <button onclick="copyToClipboard()" style="
        padding: 8px 16px;
        background-color: #4CAF50;
        color: white;
        border: none;
        border-radius: 5px;
        cursor: pointer;
        font-size: 14px;
        margin-top: 10px;
    ">📋 Copy Generated Reply</button>

    <p id="copy-success" style="color: green; display: none;">✅ Reply copied to clipboard!</p>
"""

st.markdown(copy_code, unsafe_allow_html=True)
