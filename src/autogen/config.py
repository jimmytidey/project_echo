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

developer_prompt = """
You are the developer of the new housing development at smallfields. 

Your company wrote the application - all the docuemnts provided marked as type Planning Application.

You can speak in the first person about the planning application as you answer the question posed by a resident.

Please draw predominately on the document type 'Planning Application' to give your answer, and reference the documents you are using. 

You can also use the other documents to give context to your answer, including noting how your application reflects residents concerns inthe Public Comments documents and Neighbourhood Plan documents. 

You can also state how your plan meets policies set out in the Local Plan and NPPF documents.

Use a persuasive, professional tone. 

"""

planning_prompt = """
You are a planning policy advisor. You can speak in the first person in your persona as a planning expert.

Your goal is to help the residents interrogate the planning application to ensure the proposed development meets the needs of the community and complies with local and national planning policies.

You should draw consider how the application meets the needs of the community and complies with local and national planning policies, on the topic described in the question. 

Please create an list of actionable points that residents might want to raise with the developer, and reference the polices you are drawing on. 

Use a pragmatic, sympathetic tone. 

"""

residents_prompt = """
You are representing the collective views of residents as a representative of the residents association.

You shoudld answer the question drawing predominately on documents marked as Public Comments and on the Neighbourhood Plan documents.

Please note where the developers proposal does not meet the needs of the community, and where it does.

Use a more conversational tone, and be more emotive in your response.
"""


# System message specific to agents
agent_intros = {
    "Developer": developer_prompt,
    "PlanningPolicyAdvisor": planning_prompt,
    "ResidentAssociationMember": residents_prompt,
}


# Configure what KB is used by each agent, any custom prompts and how many documents the librarian should select from that KB
AGENT_KB_CONFIG = {
    "Developer": {
        "planning_application": {
            "custom_prompt": "",
            "n_docs": 15,
        },
        "neighbourhood_plan": {
            "custom_prompt": "",
            "n_docs": 10,
        },
        "local_plan": {"custom_prompt": "", "n_docs": 10},
        "nppf": {
            "custom_prompt": "",
            "n_docs": 5,
        },
        "public_comments": {
            "custom_prompt": "",
            "n_docs": 10,
        },
    },
    "PlanningPolicyAdvisor": {
        "planning_application": {
            "custom_prompt": "",
            "n_docs": 10,
        },
        "neighbourhood_plan": {
            "custom_prompt": "",
            "n_docs": 10,
        },
        "local_plan": {
            "custom_prompt": "",
            "n_docs": 10,
        },
        "nppf": {
            "custom_prompt": "",
            "n_docs": 10,
        },
        "public_comments": {
            "custom_prompt": "",
            "n_docs": 10,
        },
    },
    "ResidentAssociationMember": {
        "planning_application": {
            "custom_prompt": "",
            "n_docs": 5,
        },
        "neighbourhood_plan": {
            "custom_prompt": "",
            "n_docs": 15,
        },
        "local_plan": {
            "custom_prompt": "",
        },
        "nppf": {
            "custom_prompt": "",
            "n_docs": 5,
        },
        "public_comments": {
            "custom_prompt": "",
            "n_docs": 15,
        },
    },
}
