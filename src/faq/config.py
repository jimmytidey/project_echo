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

# Configure what KB is used, any custom prompts and how many documents should be selected from that KB
KB_CONFIG = {
    "Documents": {
        "planning_application": {
            "n_docs": 10,
        },
        "neighbourhood_plan": {
            "n_docs": 10,
        },
        "local_plan": {
            "n_docs": 10,
        },
        "nppf": {
            "n_docs": 10,
        },
    },
    "Images": {
        "planning_application_images": {
            "custom_prompt": "No logos or stock looking photos. Only informative images.",
            "n_docs": 5,
        },
    },
}
