"""Defines all the settings of the groupchat. This includes how messages are displayed, adding messages to md file
and function to create groupchat with configured panel of agents and parameters."""

import time
import streamlit as st
from streamlit_extras.stylable_container import stylable_container
import autogen
import uuid
from src.autogen.agents import moderator_agent, configure_panel
from .config import llm_config


class CustomGroupChatManager(autogen.GroupChatManager):
    def _process_received_message(self, message, sender, silent):
        """Processes messages from agents and renders them for streamlit UI.
        Formats messages with agents names, displayed messsages in styled container and appends messages
        to output/Autogen_Chat_Summary.md"""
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


def create_group_chat(question, selected_method, response_length, use_images):
    """
    Create a group chat with the specified agents and settings.
    """
    personas_agents = configure_panel(question, response_length, use_images)

    # Create a group chat with the specified agents
    groupchat = autogen.GroupChat(
        agents=[moderator_agent] + personas_agents,
        messages=[],
        allow_repeat_speaker=False,
        # speaker_selection_method="random",
        speaker_selection_method=selected_method,
        max_round=len(personas_agents)
        + 1,  # Number of messages (currently 1 per agent)
        select_speaker_message_template=autogen.GroupChat.select_speaker_message_template,
    )

    return CustomGroupChatManager(groupchat=groupchat, llm_config=llm_config)
