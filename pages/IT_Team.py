import json
import streamlit as st
import re

from dotenv import load_dotenv

from src.crew_ai.crew import CrewAi


load_dotenv()

st.markdown("<h2 style='text-align: center;'>Start Your Code</h2>", unsafe_allow_html=True)

if 'topic' not in st.session_state:
    st.session_state.topic = ""
    
language = st.text_input(
    "Programming Language",
    placeholder="e.g., Python, JavaScript, Java",
    help="Specify the programming language you want to use",
    key="language"
)

objective = st.text_input(
    "What do you want to build?",
    placeholder="e.g., hello world, sum of two numbers, etc.",
    help="Specify the objective of your code",
    key="objective"  
)

run_button = st.button("🚀 Start Project", type="primary", use_container_width=True)

st.write("")

results_container = st.container()

if 'results' not in st.session_state:
    st.session_state.results = None

if run_button:
    if not language or not objective:
        st.error("Please enter both the programming language and the objective.")
    else:
        with st.status("🤖 working... This may take several minutes.", expanded=True) as status:
            try:
                code_gen_crew = CrewAi().crew()

                results = code_gen_crew.kickoff(
                    inputs={
                        'language': language,
                        'objective': objective
                    }
                )              

                st.session_state.results = results
                status.update(label="✅ Code generation completed!", state="complete", expanded=True)                
               
                try:                    
                    if isinstance(results, str):
                        try:
                            results_dict = json.loads(results)
                        except:
                            results_dict = results
                    else:
                        results_dict = results

                    content = results_dict.raw
                    tasks = results_dict.tasks_output
                  
                    st.markdown("## 🤖 Project Summary")
                    st.markdown(content)                    
                   
                    for task in tasks:
                        st.markdown(f"### {task.agent}")
                        if task.raw:                              
                            st.markdown(task.raw)                            
                        else:
                           st.write(task)
                except Exception as format_error:
                    st.warning(f"Couldn't parse results nicely. Showing raw output: {str(format_error)}")
                    st.write(results)
            except Exception as e:
                status.update(label="❌ Error occurred", state="error")
                st.error(f"An error occurred: {str(e)}")
                st.stop()