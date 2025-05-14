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

use_images = st.sidebar.toggle("Include images for context", value=True)

st.title("🧠 Virtual Focus Group (Sequential)")
st.write("Ask a question, and each participant will respond.")

selection_methods = {"Round Robin": "round_robin", "Random": "random"}

selection_choice = st.sidebar.selectbox(
    "Choose how the next agent should be selected:", list(selection_methods.keys())
)

selected_method = selection_methods[selection_choice]

question = st.text_area("Enter your question:")

if st.button("Run focus group") and question and selected_method:
    fg = FocusGroup()
    fg.run_chat(question, selected_method, response_length=150, use_images=use_images)
