"""Frontend for chatbot style assistant to explore documentation.
Users can ask the Azure OpenAI llm questions about the documentation."""

import streamlit as st
from src.faq.faq import get_answer, reset_history

from PIL import Image, UnidentifiedImageError
from pathlib import Path

st.title("Explore the Documentation")

use_images = st.sidebar.toggle("Include images for context", value=True)

# Initialize session state for chat
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.chat_message("assistant"):
    st.markdown(
        """ This prototype helps users explore the planning documentation for a proposed development in the village of Smallfields in Surrey. """
    )
with st.expander("Unsure of what to ask?"):
    st.markdown(""" Here are some suggestions of what to ask:
                \n- How will the development impact local traffic and transportation?
                \n- What measures are being taken to address flooding concerns?
                \n- How will the development affect local schools, particularly Burstow Primary School?
                \n- What are the environmental impacts of the development?
                """)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input for new question
if prompt := st.chat_input("Ask your question here..."):
    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get response from backend
    try:
        with st.spinner("Loading..."):
            response = get_answer(prompt, use_images)
    except Exception:
        st.error("Try rephasing or asking a different question.")
        st.stop()

    if st.session_state.get("faq_image_data"):
        with st.expander("🔍 Image Used"):
            for entry in st.session_state["faq_image_data"]:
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
    if st.session_state.get("faq_agent_docs"):
        with st.expander("🔍 Documents Used"):
            for doc in st.session_state["faq_agent_docs"]:
                if not doc:
                    st.markdown("_No documents used._")
                else:
                    st.markdown(f"**Filename**: `{doc['filename']}`")
                    st.markdown(f"**Summary**: {doc['summary']}")
                    st.markdown("---")

    # Display response
    st.chat_message("assistant").markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})


if st.button("Start a new conversation"):
    reset_history()
    st.session_state.messages.clear()
    st.rerun()
