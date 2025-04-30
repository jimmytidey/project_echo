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

    def run_chat(self, question: str, selected_method: str, response_length: int):
        st.markdown("### Chat responses:")
        if question:
            if "chat_initiated" not in st.session_state:
                st.session_state.chat_initiated = False
                if not st.session_state.chat_initiated:
                    context = Context()
                    planning_context_string = context.get_context(
                        question, "planning_info"
                    )
                    public_context_string = context.get_context(
                        question, "public_comments"
                    )
                    future_context_string = context.get_context(
                        question, "future_resident"
                    )
                    manager = create_group_chat(
                        planning_context_string,
                        public_context_string,
                        future_context_string,
                        selected_method,
                        response_length,
                    )
                    moderator_agent.initiate_chat(
                        manager, message="Question: " + question
                    )

                    st.session_state.chat_initiated = True
