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


# Configure what KB is used by each agent, any custom prompts and how many documents the librarian should select from that KB
AGENT_KB_CONFIG = {
    "Developer": {
        "planning_info": {
            "custom_prompt": "Custom prompt for Developer using planning_info KB",
            "n_docs": 2,
        },
    },
    "PlanningPolicyAdvisor": {
        "planning_info": {
            "custom_prompt": "Custom prompt for PlanningPolicyAdvisor using planning_info KB",
            "n_docs": 3,
        }
    },
    "ResidentAssociationMember": {
        "public_comments": {
            "custom_prompt": "Custom prompt for ResidentAssociationMember using public_comments KB",
            "n_docs": 5,
        }
    },
}
