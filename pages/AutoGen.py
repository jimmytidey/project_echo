import streamlit as st
from src.autogen.focus_group import FocusGroup

from dotenv import load_dotenv

load_dotenv()

# Streamlit UI
st.logo(
    "assets/echo_logo_light.png",
    size="large",
    link=None,
    icon_image="assets/logo.png",
)
st.set_page_config(page_title="Sequential Focus Group", layout="centered")

st.title("🧠 Virtual Focus Group (Sequential)")
st.write("Ask a question, and each participant will respond in order.")

question = st.text_area("Enter your question:")

if st.button("Run focus group") and question:
    fg = FocusGroup()
    fg.run_chat(question)
