import streamlit as st
from autogen import UserProxyAgent
from src.autogen.agents import personas_agents

class FocusGroup:
    def __init__(self):
        self.user = UserProxyAgent(
            name="User",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=5,
            system_message="The user who started the group discussion.",
            default_auto_reply="Reply `TERMINATE` if the task is done.",
            is_termination_msg=lambda x: "TERMINATE" in x.get("content", ""),
            code_execution_config={"use_docker": False}
        )

    def run_chat(self, question: str):
        st.markdown("### Chat responses:")
        for agent in personas_agents:
            st.markdown(f"#### {agent.name}")
            agent.reset()
            # Initialize the conversation with a user message
            agent.receive({"content": question}, sender=self.user)
            reply = agent.generate_reply(sender=self.user)
            st.markdown(reply)
            st.markdown("---")