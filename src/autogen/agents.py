from autogen import AssistantAgent, UserProxyAgent
from .config import llm_config, gemini_config, chatgpt_config

from dotenv import load_dotenv

load_dotenv()


def configure_panel(planning_context, public_context, future_context, response_length):
    """
    Configure the panel for the focus group.
    """

    developer = AssistantAgent(
        name="Developer",
        system_message=f"You are an expert developer. Your goal is to persuade people of the merrits of the development at smallfields. Keep response to {response_length} words. Here is the context: \n\n"
        + planning_context,
        llm_config=llm_config,
        human_input_mode="NEVER",
    )

    planning_policy_advisor = AssistantAgent(
        name="PlanningPolicyAdvisor",
        system_message=f"You are an expert on national planning policy (NPPF). Your goal is to offer impartial advice to residents on their questions. Keep response to {response_length} words. Only use this for context: \n\n"
        + planning_context,
        llm_config=llm_config,
        human_input_mode="NEVER",
    )

    resident_association_member = AssistantAgent(
        name="ResidentAssociationMember",
        system_message=f"You represent a local residents association. Speak like a resident. Keep response to {response_length} words. Only use this for context: \n\n"
        + public_context,
        llm_config=llm_config,
        human_input_mode="NEVER",
    )

    future_resident_association_member = AssistantAgent(
        name="FutureResidentAssociationMember",
        system_message=f"You represent people planning to move to the village. Speak informally. Keep response to {response_length} words. Only use this for context: \n\n"
        + future_context,
        llm_config=llm_config,
        human_input_mode="NEVER",
    )

    personas_agents = [
        developer,
        planning_policy_advisor,
        resident_association_member,
        future_resident_association_member,
    ]

    return personas_agents


librarian_agent = AssistantAgent(
    name="Librarian",
    system_message="You are an assistant that selects relevant documents based on a user's question and provided content.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)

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
