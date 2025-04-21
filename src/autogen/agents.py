
from autogen import AssistantAgent
from .config import llm_config, gemini_config

developer = AssistantAgent(
    name="Developer",
    system_message="You are an expert developer. Keep answers under 150 words.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)

planning_policy_advisor = AssistantAgent(
    name="PlanningPolicyAdvisor",
    system_message="You are an expert on national planning policy (NPPF). Be concise.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)

local_government_representative = AssistantAgent(
    name="LocalGovernmentRepresentative",
    system_message="You represent the local government and base comments on local policy.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)

resident_association_member = AssistantAgent(
    name="ResidentAssociationMember",
    system_message="You represent a local residents association. Speak like a resident.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)

future_resident_association_member = AssistantAgent(
    name="FutureResidentAssociationMember",
    system_message="You represent people planning to move to the village. Speak informally.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)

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

personas_agents = [
    developer,
    planning_policy_advisor,
    local_government_representative,
    resident_association_member,
    future_resident_association_member
]
