"""Frontend for crewai focus group.
Allows users to input question and certain selections."""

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

agents_file_location = os.path.join("src", "crew_ai", "config", "agents.yaml")
with open(agents_file_location, "r") as file:
    agent_file_data = yaml.safe_load(file)

st.sidebar.markdown("**Who you are chatting with?**")
st.sidebar.markdown("Turn the agents on or off to see how responses change")

enabled_responses = {}
for agent_name, data in agent_file_data.items():
    role = data.get("role", agent_name)
    enabled_responses[agent_name] = st.sidebar.toggle(
        role.replace("_", " "), value=True
    )

folder = "output"


load_dotenv()

st.markdown("<h2 style='text-align: center;'></h2>", unsafe_allow_html=True)

if "topic" not in st.session_state:
    st.session_state.topic = ""

with st.chat_message("assistant"):
    st.markdown(
        """ This prototype explores asking a question to a team of experts to explore planning documentation for a proposed development in the village of Smallfields in Surrey. """
    )

if "crew_messages" not in st.session_state:
    st.session_state.crew_messages = []

if question := st.chat_input("Type a new question..."):
    # Show user message
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.crew_messages.append({"role": "user", "content": question})

response_length = st.sidebar.number_input(
    "Choose how many words each response should be:", value=150
)

st.write("")

results_container = st.container()

if "results" not in st.session_state:
    st.session_state.results = None

if question and response_length:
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
                        used_files.append(f"{agent_name}.md")
                        used_agents.append(agent_name)
                        used_tasks.append(f"{agent_name}_Expertise")

                code_gen_crew = CrewAi(question)
                selected_agents = [
                    getattr(code_gen_crew, name)() for name in used_agents
                ]
                selected_tasks = [getattr(code_gen_crew, name)() for name in used_tasks]
                code_gen_crew = Crew(
                    agents=selected_agents, tasks=selected_tasks, verbose=True
                )

                results = code_gen_crew.kickoff(
                    inputs={"question": question, "response_length": response_length}
                )

                st.session_state.results = results
                status.update(
                    label="Responses generated",
                    state="complete",
                    expanded=True,
                )

                try:
                    for file_name, agent_name in zip(used_files, used_agents):
                        file_path = os.path.join(folder, file_name)
                        with open(file_path, "r", encoding="utf-8") as file:
                            content = file.read()
                            with st.chat_message("assistant"):
                                st.markdown(f"*{agent_name.replace('_', ' ')}*")
                                st.markdown(content)

                except Exception as format_error:
                    st.warning(
                        f"Couldn't parse results nicely. Showing raw output: {str(format_error)}"
                    )
                    st.write(results)
            except Exception as e:
                status.update(label="❌ Error occurred", state="error")
                st.error(f"An error occurred: {str(e)}")
                st.stop()
