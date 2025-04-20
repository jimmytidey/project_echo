import streamlit as st
from src.autogen.focus_group import FocusGroup

# Streamlit UI
st.set_page_config(page_title="Sequential Focus Group", layout="centered")

st.title("🧠 Virtual Focus Group (Sequential)")
st.write("Ask a question, and each participant will respond in order.")

question = st.text_area("Enter your question:")

if st.button("Run focus group") and question:
    fg = FocusGroup()
    fg.run_chat(question)