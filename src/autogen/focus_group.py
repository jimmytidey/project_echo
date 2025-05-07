import streamlit as st
from src.autogen.context import Context
from autogen import UserProxyAgent
from src.autogen.agents import moderator_agent
from src.autogen.group_chat_manager import create_group_chat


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
        agent_kb_selections,
    ):
        if question:

            manager = create_group_chat(
                question,
                agent_kb_selections,
                selected_method,
                response_length,
            )
            if "agent_docs" in st.session_state:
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
