import json
import streamlit as st
import re
import os
import yaml

from dotenv import load_dotenv

from src.crew_ai.crew import CrewAi
from crewai import Crew

agents_file_location = os.path.join('src', 'crew_ai', 'config', 'agents.yaml')
with open (agents_file_location, 'r') as file:
    agent_file_data = yaml.safe_load(file)


st.sidebar.title('Agents')

enabled_responses = {}
for agent_name, data in agent_file_data.items():
    role = data.get('role', agent_name)
    enabled_responses[agent_name] = st.sidebar.toggle(role)


markdown_files = [
     "Developer.md",
     "Planning_Policy_Advisor.md",
     "Resident_Association_Member.md",
 ]

folder = "output"

def parse_multiple_responses(content):
    """
    Parses content with *Name*\nMessage format into (name, message) pairs.
    """
    pattern = r"\*(.+?)\*\s*\n(.+?)(?=(\n\*|$))"
    matches = re.findall(pattern, content, re.DOTALL)
    return [(name.strip(), msg.strip()) for name, msg, _ in matches]


load_dotenv()

st.markdown(
    "<h2 style='text-align: center;'>Start Your Discussion</h2>", unsafe_allow_html=True
)

if "topic" not in st.session_state:
    st.session_state.topic = ""

question = st.text_input(
    "Question",
    help="Specify the question you would like the group to discuss.",
    key="question",
)

run_button = st.button("🚀 Start Discussion", type="primary", use_container_width=True)

st.write("")

results_container = st.container()

if "results" not in st.session_state:
    st.session_state.results = None

if run_button:
    if not question:
        st.error("Please enter the question you would like to ask.")
    else:
        with st.status(
            "🤖 working... This may take several minutes.", expanded=True
        ) as status:
            try:
                used_agents = []
                used_tasks = []
                used_files = []
                for agent_name, state in enabled_responses.items():
                    print('Incoming Name:', agent_name)
                    if state:
                        used_files.append(f"{agent_name}.md")
                        used_agents.append(agent_name)
                        used_tasks.append(f"{agent_name}_Expertise")

                # markdown_files = [
                #     "Developer.md",
                #     "Planning_Policy_Advisor.md",
                #     "Resident_Association_Member.md",
                # ])
                code_gen_crew = CrewAi()
                selected_agents = [getattr(code_gen_crew, name)() for name in used_agents]
                print('Selected agents are:', selected_agents)
                selected_tasks = [getattr(code_gen_crew, name)() for name in used_tasks]
                print('Selected tasks are:', selected_tasks)
                code_gen_crew = Crew(agents = selected_agents, tasks = selected_tasks, verbose = True)

                results = code_gen_crew.kickoff(
                    inputs={
                        "question": question,
                    }
                )

                st.session_state.results = results
                status.update(
                    label="✅ Discussion completed!",
                    state="complete",
                    expanded=True,
                )

                try:
                    st.markdown("## Discussion")
                    for file_name in used_files:
                         file_path = os.path.join(folder, file_name)
                         with open(file_path, "r", encoding="utf-8") as file:
                             content = file.read()
                             responses = parse_multiple_responses(content)
                             for name, message in responses:
                                 with st.chat_message(name):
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
