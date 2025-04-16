__import__("pysqlite3")
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import json
import streamlit as st
import re
import os
import yaml

from dotenv import load_dotenv

from src.crew_ai.crew import CrewAi
from crewai import Crew


st.set_page_config(layout="centered")

st.logo(
    "assets/echo_logo_light.png",
    size="large",
    link=None,
    icon_image="assets/logo.png",
)

st.markdown(
    """
    <style>  

    div[data-testid="stHorizontalBlock"] > div {
        background-color: #F0F2F6;
        padding: 20px;
        border-radius: 10px;
    }

    textarea {
        background-color: #fff !important;
    }    

    [data-testid="stFileUploaderDropzone"] {
        background-color: #fff !important;
        padding: 10px !important;
        border-radius: 8px !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

agents_file_location = os.path.join("src", "crew_ai", "config", "agents.yaml")
with open(agents_file_location, "r") as file:
    agent_file_data = yaml.safe_load(file)


st.sidebar.title("Ask questions about the Smallfield planning proposal")
st.sidebar.markdown("**Who you are chatting with?**")
st.sidebar.markdown("Turn the agents on or off to see how responses change")

enabled_responses = {}
for agent_name, data in agent_file_data.items():
    role = data.get("role", agent_name)
    enabled_responses[agent_name] = st.sidebar.toggle(
        role.replace("_", " "), value=True
    )

folder = "output"


def parse_multiple_responses(content):
    """
    Parses content with *Name*\nMessage format into (name, message) pairs.
    """
    pattern = r"\*(.+?)\*\s*\n(.+?)(?=(\n\*|$))"
    matches = re.findall(pattern, content, re.DOTALL)
    return [(name.strip(), msg.strip()) for name, msg, _ in matches]


load_dotenv()

st.markdown("<h2 style='text-align: center;'></h2>", unsafe_allow_html=True)

if "topic" not in st.session_state:
    st.session_state.topic = ""

with st.chat_message("assistant"):
    st.markdown(""" Welcome to this conversation about the potential development in the Smallfield area. We have a panel of specialists that you’ve selected to hear from to answer your questions. Each of them brings a wealth of knowledge an experience that will help us explore the various facets of this development.
\nPlease feel free to ask about any aspect of the development, from housing and infrastructure to environmental impact and community benefits.
\nSome examples of what you may want to ask are:
\n“How are you mitigating the significant increase in traffic that comes from an additional 50 homes?”
\n“A community green sounds great, but I am concerned about how it affects wildlife in the area. How are you mitigating that?”
 """)

if "messages" not in st.session_state:
    st.session_state.messages = []

if question := st.chat_input("Type a new question..."):
    # Show user message
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.messages.append({"role": "user", "content": question})

st.write("")

results_container = st.container()

if "results" not in st.session_state:
    st.session_state.results = None

if question:
    if not question:
        st.error("Please enter the question you would like to ask.")
    else:
        with st.chat_message("assistant"):
            st.markdown(""" Great question, here is how our experts would respond:""")
        with st.status("Loading...", expanded=True) as status:
            try:
                used_agents = []
                used_tasks = []
                used_files = []
                for agent_name, state in enabled_responses.items():
                    if state:
                        print(agent_name)
                        used_files.append(f"{agent_name}.md")
                        used_agents.append(agent_name)
                        used_tasks.append(f"{agent_name}_Expertise")

                code_gen_crew = CrewAi()
                selected_agents = [
                    getattr(code_gen_crew, name)() for name in used_agents
                ]
                selected_tasks = [getattr(code_gen_crew, name)() for name in used_tasks]
                code_gen_crew = Crew(
                    agents=selected_agents, tasks=selected_tasks, verbose=True
                )

                results = code_gen_crew.kickoff(
                    inputs={
                        "question": question,
                    }
                )

                st.session_state.results = results
                status.update(
                    label="Responses generated",
                    state="complete",
                    expanded=True,
                )

                try:
                    for file_name in used_files:
                        file_path = os.path.join(folder, file_name)
                        with open(file_path, "r", encoding="utf-8") as file:
                            content = file.read()
                            responses = parse_multiple_responses(content)
                            for name, message in responses:
                                with st.chat_message("assistant"):
                                    st.markdown(f"*{name}*")
                                    st.markdown(message)

                except Exception as format_error:
                    st.warning(
                        f"Couldn't parse results nicely. Showing raw output: {str(format_error)}"
                    )
                    st.write(results)
            except Exception as e:
                status.update(label="❌ Error occurred", state="error")
                st.error(f"An error occurred: {str(e)}")
                st.stop()
