import streamlit as st
from autogen.ui import render_header, render_chat_input
from agents.personas import personas_agents
from agents.moderator import moderator_agent
from agents.user_proxy import user_proxy
from chat.groupchat import CustomGroupChat, CustomGroupChatManager
from autogen.config import llm_config

render_header()

groupchat = CustomGroupChat(
    agents=[user_proxy, moderator_agent] + personas_agents,
    messages=[],
    speaker_selection_method=CustomGroupChat.custom_speaker_selection_func,
    max_round=15,
    select_speaker_message_template=CustomGroupChat.select_speaker_message_template
)

manager = CustomGroupChatManager(groupchat=groupchat, llm_config=llm_config)

user_input, kickoff = render_chat_input()

if kickoff and not st.session_state.get("chat_initiated"):
    moderator_agent.initiate_chat(manager, message=user_input)
    st.session_state.chat_initiated = True

st.stop()
