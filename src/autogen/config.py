import os

from dotenv import load_dotenv

load_dotenv()

llm_config = {
    "cache_seed": 42,
    "config_list": [
        {
            "model": os.getenv("AZURE_MODEL_NAME"),
            "api_key": os.getenv("AZURE_API_KEY"),
            "base_url": os.getenv("AZURE_API_BASE"),
            "api_type": "azure",
            "api_version": os.getenv("AZURE_API_VERSION"),
        },
    ],
    "temperature": 0.1,
}

# System message specific to agents
agent_intros = {
    "Developer": "You are an expert developer. Your goal is to persuade people of the merrits of the development at smallfields.",
    "PlanningPolicyAdvisor": "You are an expert on national planning policy (NPPF). Your goal is to offer impartial advice to residents on their questions.",
    "ResidentAssociationMember": "You represent a local residents association. Speak like a resident.",
}

# Mapping how knowledge bases are displayed in UI for selection and how filepaths are named in knowledge folder
document_type_map = {
    "Planning Information": "planning_info",
    "Public Comments": "public_comments",
    "Aesthetic": "aesthetic",
}

# Mapping agents to their default knowledge base
agent_default_kbs = {
    "Developer": ["Planning Information"],
    "PlanningPolicyAdvisor": ["Planning Information"],
    "ResidentAssociationMember": ["Public Comments"],
}

AGENT_KB_CONFIG = {
    "Developer": {
        "Planning Information": {
            "custom_prompt": "Custom prompt for Agent1 and KB1",
            "n_docs": 3,
        },
        "Public Comments": {
            "custom_prompt": "Another custom prompt for Agent1 and KB2",
            "n_docs": 4,
        },
    },
    "PlanningPolicyAdvisor": {
        "Planning Information": {
            "custom_prompt": "Custom prompt for Agent2 and KB1",
            "n_docs": 5,
        }
    },
    "ResidentAssociationMember": {
        "Public Comments": {
            "custom_prompt": "Custom prompt for Agent2 and KB1",
            "n_docs": 5,
        }
    },
}
