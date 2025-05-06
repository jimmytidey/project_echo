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
            context = Context()

            context.set_librarian_prompt(
                "planning_info",
                """
                User Question: {question}

                Below is a list of documents and their summaries:
                {entries}

                Based on the summaries, return a list (up to 5) of the most relevant document file paths to the question. 
                Only choose from the paths in the list above. Format your response as a machine readble JSON array without any other text.
                """,
            )
            context.set_librarian_prompt(
                "public_comments",
                """
                User Question: {question}

                Below is a list of documents and their summaries:
                {entries}

                Based on the summaries, return a list (up to 5) of the most relevant document file paths to the question. 
                Only choose from the paths in the list above. Format your response as a machine readble JSON array without any other text.
                """,
            )
            context.set_librarian_prompt(
                "future_resident",
                """
                User Question: {question}

                Below is a list of documents and their summaries:
                {entries}

                Based on the summaries, return a list (up to 5) of the most relevant document file paths to the question. 
                Only choose from the paths in the list above. Format your response as a machine readble JSON array without any other text.
                """,
            )
            
            planning_context_string, planning_docs = context.get_context(
                question, "planning_info"
            )
            public_context_string, public_docs = context.get_context(
                question, "public_comments"
            )
            future_context_string = context.get_context(
                question, "future_resident"
            )
            st.session_state["agent_docs"] = {
            "Developer": planning_docs,
            "PlanningPolicyAdvisor": planning_docs,
            "ResidentAssociationMember": public_docs,
            }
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
