"""Defines persona agents for focus group and other agents moderator and chunking agent."""

from autogen import AssistantAgent
from .context import Context
import streamlit as st
from .config import llm_config, agent_intros

from dotenv import load_dotenv

load_dotenv()


def configure_panel(question, response_length, use_images):
    """
    Configure the panel for the focus group.
    """
    personas_agents_dict = {}

    context = Context()
    agent_kb_selections = context.agent_kb_selections

    agent_context_map, kb_summary_map, image_data = context.get_selected_context(
        agent_kb_selections, question, use_images
    )

    # Store image data and agent docs in session state for further use to print in frontend
    st.session_state["image_data"] = image_data
    st.session_state["agent_docs"] = kb_summary_map

    # Configure agents using their intros and selected knowledge bases for context
    for agent_name, kb_contexts in agent_context_map.items():
        if not kb_contexts:
            continue
        combined_context = ""
        for kb_context in kb_contexts:
            combined_context += f"{kb_context['context']}"

        # If images are being used, let agents reference images in their response
        images_context = (
            f"\nAnd use the following images descriptions to answer the question and reference the image name: {image_data}."
            if use_images
            else ""
        )

        # Combine the system message for this agent, including context and images context (if any)
        system_message = (
            f"{agent_intros[agent_name]}\n"
            f"Keep response to {response_length}. Only use this for context: {combined_context}"
            f"{images_context}."
        )

        personas_agents_dict[agent_name] = AssistantAgent(
            name=agent_name,
            system_message=system_message,
            llm_config=llm_config,
            human_input_mode="NEVER",
        )

    personas_agents = list(personas_agents_dict.values())

    if not personas_agents:
        st.error(
            "No relevant documents found for this question. Please try a different question."
        )
        st.stop()

    return personas_agents


chunking_agent = AssistantAgent(
    name="Chunker",
    system_message="You are an assistant that takes a document and extracts a summary and quotes relevant sections.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)

# The AI agent assistant corresponds to the configuration file and adds a cache.
# The role of the configuration is to give the agent a powerful "brain" and cache memory.
moderator_agent = AssistantAgent(
    name="Moderator",
    system_message=""" 
    Guide the discussion by asking residents questions and ensure balanced participation.
    Do not reply more than once before another group member speaks again.
    You can answer group members questions, but you do not offer additional information.
    Do not offer opinions about the topic or user_input, only moderate the conversation.
    Do not say thank you or the end.""",
    llm_config=llm_config,
    human_input_mode="NEVER",
)
