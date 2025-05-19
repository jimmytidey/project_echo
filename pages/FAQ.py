import streamlit as st
from src.faq.faq import get_answer, reset_history

st.title("Explore the Documentation")

# Initialize session state for chat
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.chat_message("assistant"):
    st.markdown(
        """ This prototype helps users explore the planning documentation for a proposed development in the village of Smallfields in Surrey. """
    )
with st.expander("Unsure of what to ask?"):
    st.markdown(""" Here are some suggestions of what to ask:
                \n- What is the scope of the proposed development?
                \n- How will the development impact local traffic and transportation?
                \n- What measures are being taken to address flooding concerns?
                \n- How will the development affect local schools, particularly Burstow Primary School?
                \n- What are the environmental impacts of the development?
                """)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input for new question
if prompt := st.chat_input("Ask your question here..."):
    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get response from backend
    try:
        with st.spinner("Loading..."):
            response = get_answer(prompt)
    except Exception:
        st.error("Try rephasing or asking a different question.")
        st.stop()

    # Display response
    st.chat_message("assistant").markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})


if st.button("Start a new conversation"):
    reset_history()
    st.session_state.messages.clear()
    st.rerun()
