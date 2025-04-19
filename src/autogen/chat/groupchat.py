
import time
import uuid
import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from autogen import GroupChat, GroupChatManager
from typing import Union, Literal
import random
from autogen import Agent


class CustomGroupChatManager(GroupChatManager):
    def __init__(self, *args, display_messages=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.display_messages = display_messages

    def _process_received_message(self, message, sender, silent):
        formatted_message = ""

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
            if isinstance(message, dict):
                if 'content' in message and message['content'].strip():
                    formatted_message = f"**{sender.name}**: {message['content']}"
                    st.session_state.setdefault("displayed_messages", []).append(message['content'])
                else:
                    return super()._process_received_message(message, sender, silent)
            elif isinstance(message, str) and message.strip():
                formatted_message = f"**{sender.name}**: {message}"
                st.session_state.setdefault("displayed_messages", []).append(message)
            else:
                return super()._process_received_message(message, sender, silent)

            if formatted_message:
                with st.chat_message(sender.name):
                    st.markdown(formatted_message + "\\n")
                    time.sleep(2)

        filename = "./output/Autogen_Chat_Summary.md"
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(formatted_message + "\\n")

        return super()._process_received_message(message, sender, silent)


class CustomGroupChat(GroupChat):
    def __init__(self, *args, moderator_agent=None, personas_agents=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.metadata["moderator_agent"] = moderator_agent
        self.metadata["personas_agents"] = personas_agents

    def speaker_selection_func(self, last_speaker: Agent) -> Union[Agent, Literal['auto', 'manual', 'random', 'round_robin'], None]:
        moderator = self.metadata.get("moderator_agent")
        personas = self.metadata.get("personas_agents", [])

        if last_speaker == moderator:
            return random.choice(personas)
        else:
            return random.choice([moderator] + personas)

    @property
    def select_speaker_message_template(self):
        return """You are in a focus group. The following roles are available:
        {roles}.
        Read the following conversation.
        Then select the next role from {agentlist} to play. 
        Only return the role.
        DO NOT choose the previous role as the next role at any circumstance.
        """
