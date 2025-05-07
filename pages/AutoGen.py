import streamlit as st
from src.autogen.focus_group import FocusGroup
from src.autogen.config import document_type_map, agent_default_kbs

from dotenv import load_dotenv

load_dotenv()

# Streamlit UI
st.logo(
    "assets/echo_logo_light.png",
    size="large",
    link=None,
    icon_image="assets/logo.png",
)
st.set_page_config(page_title="Sequential Focus Group", layout="centered")

st.title("🧠 Virtual Focus Group (Sequential)")
st.write("Ask a question, and each participant will respond.")

selection_methods = {"Round Robin": "round_robin", "Random": "random"}

selection_choice = st.sidebar.selectbox(
    "Choose how the next agent should be selected:", list(selection_methods.keys())
)

response_length = st.sidebar.number_input(
    "Choose how many words each response should be:", value=150
)

knowledge_bases = document_type_map.keys()
agents = agent_default_kbs.keys()
default_kb_selections = agent_default_kbs

agent_kb_selections = {}

st.sidebar.markdown("**Select knowledge base(s) for each agent**")

for agent in agents:
    selected_kbs = st.sidebar.multiselect(
        f"{agent}:",
        options=knowledge_bases,
        default=default_kb_selections.get(agent, []),
        key=agent,
    )
    agent_kb_selections[agent] = selected_kbs


selected_method = selection_methods[selection_choice]

question = st.text_area("Enter your question:")

if (
    st.button("Run focus group")
    and question
    and selected_method
    and response_length
    and agent_kb_selections
):
    fg = FocusGroup()
    fg.run_chat(question, selected_method, response_length, agent_kb_selections)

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