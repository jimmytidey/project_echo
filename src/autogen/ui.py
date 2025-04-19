import streamlit as st
from streamlit_extras.stylable_container import stylable_container

def render_header():
    st.set_page_config(page_title="Virtual Focus Group", page_icon="🤖", layout="wide")
    with stylable_container(
        key="outer_container",
        css_styles="""
            {
                border: 2px solid rgba(49, 51, 63, 0.2);
                border-radius: 0.5rem;
                padding: calc(1em - 1px);
                box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19);
            }
        """,
    ):
        st.markdown("<h4 style='text-align: center;'>Virtual Focus Group</h4>", unsafe_allow_html=True)
        st.markdown("""
            <h6 style='text-align: center;'>
            The focus group consists of a moderator and a group of personas (developer, planning policy advisor,
            local government representative, current and future resident association representatives).<br><br>
            The moderator will guide the discussion, while the personas will provide feedback. The discussion will
            last for 15 rounds unless terminated earlier by the agents.
            </h6>
        """, unsafe_allow_html=True)

def render_chat_input():
    with st.container(height=800):
        user_input = st.text_area("Question:")
        with stylable_container(
            key="green_button2",
            css_styles="button { box-shadow: 2px 0 7px 0 grey; }"
        ):
            kickoff = st.button("Start Group Chat")
    return user_input, kickoff
