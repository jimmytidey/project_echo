import streamlit as st
from autogen import UserProxyAgent
from src.autogen.agents import moderator_agent
from src.autogen.group_chat_manager import create_group_chat
from PIL import Image, UnidentifiedImageError
from pathlib import Path


class FocusGroup:
    def __init__(self):
        self.user = UserProxyAgent(
            name="User",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=5,
            system_message="The user who started the group discussion.",
            default_auto_reply="Reply `TERMINATE` if the task is done.",
            is_termination_msg=lambda x: "TERMINATE" in x.get("content", ""),
            code_execution_config={"use_docker": False},
        )

    def run_chat(
        self,
        question: str,
        selected_method: str,
        response_length: int,
        use_images: bool,
    ):
        if question:
            manager = create_group_chat(
                question, selected_method, response_length, use_images
            )
            if st.session_state.get("image_data"):
                st.markdown("### 🖼️ Images Used by All Agents")
                with st.expander("🔍 Image Context Used"):
                    for entry in st.session_state["image_data"]:
                        try:
                            image_path = Path(entry["filename"]).as_posix()
                            st.image(
                                Image.open(Path("knowledge") / image_path),
                                caption=f"{Path(entry['filename'])}",
                            )
                            st.markdown(f"**Description:**\n\n{entry['summary']}")
                            st.markdown("---")
                        except FileNotFoundError:
                            st.warning(
                                f"The file {Path('knowledge') / image_path} was not found."
                            )
                            st.markdown("---")
                        except UnidentifiedImageError:
                            st.warning(
                                f"The file {Path('knowledge') / image_path} could not be opened."
                            )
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
