import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from src.autogen.ui import render_header, render_chat_input
from src.autogen.config import llm_config
from src.autogen.agents.personas import personas_agents
from src.autogen.agents.moderator import moderator_agent
from src.autogen.agents.user_proxy import user_proxy
from src.autogen.chat.groupchat import CustomGroupChat, CustomGroupChatManager

render_header()

groupchat = CustomGroupChat(
    agents=[user_proxy, moderator_agent] + personas_agents, 
    messages=[], 
    speaker_selection_method=CustomGroupChat.custom_speaker_selection_func,
    #speaker_selection_method="random",
    #speaker_selection_method="round_robin",
    max_round=15, 
    select_speaker_message_template=CustomGroupChat.select_speaker_message_template
)

manager = CustomGroupChatManager(groupchat=groupchat, llm_config=llm_config)


with stylable_container(
    key="chat_container",
    css_styles="""
        {
            border: 2px solid rgba(49, 51, 63, 0.2);
            border-radius: 0.5rem;
            padding: 1em;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        }
    """,
):
    with st.container(height=800):
        user_input = st.text_area("Question:")

        with stylable_container(
            key="green_button2",
            css_styles=r"""
                {
                    border: 1px solid rgba(49, 51, 63, 0.2);
                    border-radius: 0.5rem;
                    padding: 1em;
                    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
                }
            """,
        ):
            kickoff = st.button("Start Group Chat")

        if kickoff and not st.session_state.get("chat_initiated", False):
            moderator_agent.initiate_chat(
                manager,
                message=user_input,
            )
            st.session_state.chat_initiated = True

st.stop()