"""Frontend for autogen focus group.
Allows users to input question and certain selections."""

import streamlit as st
from src.autogen.group_chat_manager import create_group_chat

from src.autogen.agents import moderator_agent
from PIL import Image, UnidentifiedImageError
from pathlib import Path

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

st.title("🧠 Virtual Focus Group")
st.markdown(
    """ This prototype explores using a conversation with a team of experts to explore planning documentation for a proposed development in the village of Smallfields in Surrey. """
)

selection_methods = {"Round Robin": "round_robin", "Random": "random"}

selection_choice = st.sidebar.selectbox(
    "Choose how the next agent should be selected:", list(selection_methods.keys())
)

selected_method = selection_methods[selection_choice]

question = st.text_area("Enter your question:")

if st.button("Run focus group") and question and selected_method:
    manager = create_group_chat(
        question, selected_method, response_length=150, use_images=use_images
    )

    if st.session_state.get("image_data"):
        st.markdown("### 🖼️ Images Used by All Agents")
        with st.expander("🔍 Image Context Used"):
            for entry in st.session_state["image_data"]:
                try:
                    image_path = Path("knowledge") / Path(entry["filename"])
                    st.image(
                        Image.open(image_path),
                        caption=f"{Path(entry['filename'])}",
                    )
                    st.markdown(f"**Description:**\n\n{entry['summary']}")
                    st.markdown("---")
                except FileNotFoundError:
                    st.warning(f"The file {image_path} was not found.")
                    st.markdown("---")
                except UnidentifiedImageError:
                    st.warning(f"The file {image_path} could not be opened.")
                    st.markdown("---")
    if st.session_state.get("agent_docs"):
        st.markdown("### 📁 Documents Used by Each Agent")
        for agent_name, docs in st.session_state["agent_docs"].items():
            with st.expander(f"🔍 {agent_name} - Documents Used"):
                if not docs:
                    st.markdown("_No documents used._")
                for doc in docs:
                    st.markdown(f"**Filename**: `{doc['filename']}`")
                    st.markdown(f"**Summary**: {doc['summary']}")
                    st.markdown("---")
    st.markdown("### Chat responses:")
    moderator_agent.initiate_chat(manager, message="Question: " + question)
