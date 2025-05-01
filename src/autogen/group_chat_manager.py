import time
import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from typing import Union, Literal
import autogen
from autogen import Agent
import random
import uuid
from src.autogen.agents import moderator_agent, configure_panel
from .config import llm_config, chatgpt_config


class CustomGroupChatManager(autogen.GroupChatManager):
    def _process_received_message(self, message, sender, silent):
        formatted_message = ""  # Initialize formatted_message as an empty string

        # Handle the case when message is a dictionary
        if isinstance(message, dict):
            if "content" in message and message["content"].strip():
                formatted_message = f"**{sender.name}**: {message['content']}"
                st.session_state.setdefault("displayed_messages", []).append(
                    message["content"]
                )
            else:
                return super()._process_received_message(message, sender, silent)
        # Handle the case when message is a string
        elif isinstance(message, str) and message.strip():
            formatted_message = f"**{sender.name}**: {message}"
            st.session_state.setdefault("displayed_messages", []).append(message)
        else:
            return super()._process_received_message(message, sender, silent)

        # Only format and display the message if the sender is not the manager
        if formatted_message and sender.name != "Admin":
            with stylable_container(
                key="container_with_borders" + str(uuid.uuid4()),
                css_styles="""
                {
                    border: 1px solid rgba(49, 51, 63, 0.2);
                    border-radius: 0.5rem;
                    padding: calc(1em - 1px);
                    box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19);
                }
                """,
            ):
                with st.chat_message(sender.name):
                    st.markdown(formatted_message + "\n")
                    time.sleep(2)

        filename = "./output/Autogen_Chat_Summary.md"

        with open(filename, "a", encoding="utf-8") as f:
            f.write(formatted_message + "\n")
        return super()._process_received_message(message, sender, silent)


class CustomGroupChat(autogen.GroupChat):
    '''
    @staticmethod
    def custom_speaker_selection_func(
        last_speaker: Agent, groupchat: autogen.GroupChat
    ) -> Union[Agent, Literal["auto", "manual", "random", "round_robin"], None]:
        if last_speaker == moderator_agent:
            return random.choice(personas_agents)
        else:
            return random.choice([moderator_agent] + personas_agents)

    select_speaker_message_template = """You are in a focus group. The following roles are available:
                {roles}.
                Read the following conversation.
                Then select the next role from {agentlist} to play.
                Only return the role.
                DO NOT choose the previous role as the next role at any circumstance.
                """
    '''


def create_group_chat(
    planning_context, public_context, future_context, selected_method, response_length
):
    """
    Create a group chat with the specified agents and settings.
    """
    personas_agents = configure_panel(
        planning_context, public_context, future_context, response_length
    )

    # Create a group chat with the specified agents
    groupchat = CustomGroupChat(
        agents=[moderator_agent] + personas_agents,
        messages=[],
        allow_repeat_speaker=False,
        # speaker_selection_method="random",
        speaker_selection_method=selected_method,
        max_round=15,
        select_speaker_message_template=CustomGroupChat.select_speaker_message_template,
    )

    return CustomGroupChatManager(groupchat=groupchat, llm_config=llm_config)
