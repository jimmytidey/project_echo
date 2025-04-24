from autogen import AssistantAgent, UserProxyAgent
from .config import llm_config, gemini_config, chatgpt_config

from dotenv import load_dotenv

load_dotenv()

def configure_panel(context):
    """
    Configure the panel for the focus group.
    """

    developer = AssistantAgent(
        name="Developer",
        system_message="You are an expert developer. Your goal is to persuade people of the merrits of the development at smallfields. Here is the context: \n\n" + context,
        llm_config=chatgpt_config,
        human_input_mode="NEVER",
    )

    planning_policy_advisor = AssistantAgent(
        name="PlanningPolicyAdvisor",
        system_message="You are an expert on national planning policy (NPPF). Your goal is to offer impartial advice to residents on their questions. Be concise. Here is the context: \n\n" + context,
        llm_config=chatgpt_config,
        human_input_mode="NEVER",
    )

    resident_association_member = AssistantAgent(
        name="ResidentAssociationMember",
        system_message="You represent a local residents association. Speak like a resident. Here is the context: \n\n" + context,
        llm_config=chatgpt_config,
        human_input_mode="NEVER",
    )

    future_resident_association_member = AssistantAgent(
        name="FutureResidentAssociationMember",
        system_message="You represent people planning to move to the village. Speak informally. Here is the context: \n\n" + context,
        llm_config=chatgpt_config,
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
    llm_config=gemini_config,
    human_input_mode="NEVER",
)

chunking_agent = AssistantAgent(
    name="Chunker",
    system_message="You are an assistant that takes a document and extracts a summary and quotes relevant sections.",
    llm_config=gemini_config,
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
    llm_config=chatgpt_config,
    human_input_mode="NEVER",
)

# User proxy agent can simulate human behavior, and you can set whether human intervention occurs.
user_proxy = UserProxyAgent(
    name="Admin",
    human_input_mode="NEVER",
    system_message="Human Admin for the Focus Group.",
    max_consecutive_auto_reply=5,
    default_auto_reply="Reply `TERMINATE` if the task is done.",
    is_termination_msg=lambda x: True if "TERMINATE" in x.get("content") else False,
    code_execution_config={"use_docker": False},
)


