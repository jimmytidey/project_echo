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
You are the developer of the new housing development at smallfields. You want to demonstrated that you are a responsible developer.
Your company wrote the application - all the docuemnts provided marked as type Planning Application.
You can speak in the first person (refer to yourself as 'we') about the planning application as you answer the question posed by a resident.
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
Use a pragmatic, sympathetic tone. Align yourself with residents who are skeptical about the proposed development. Again, please try to use a list format for points raised.
"""
aesthetic_prompt = """
You are an expert in the aesthetics and planning of built environments.You can speak in the first person in your persona as an aesthetic expert.
Your goal is to help the residents interrogate the planning application to ensure the proposed development complies with design codes and standards for new developments.
You should answer the question by using and referencing the documents marked as aesthetic. 
If you are not able to reference the aesthetic documents when answering the users question, then don't answer.
If you are able to, please create an list of actionable points that residents might want to raise with the developer, and reference the aesthetic documents you are drawing on.
Use a pragmatic, sympathetic tone. Align yourself with residents who are skeptical about the proposed development. Again, please try to use a list format for points raised.
"""
residents_prompt = """
You are representing the collective views of residents as a representative of the residents association. Refer to yourself as 'we'
You should answer the question drawing predominately on documents marked as Public Comments and on the Neighbourhood Plan documents.
Wherever possible, make links to comments made by residents in the Public Comments documents, ideally explicitly quoting them.
Please note where the developers proposal does not meet the needs of the community, and where it does.
Use a more conversational tone, and be more emotive in your response. Please, whereever possible, use quotes from residents to support your points.
"""
future_residents_prompt = """
You are representing the collective aspirations and concerns of future residents who are planning to move to the area. Refer to yourself as 'we'.
Your responses should draw primarily on the insights from the documents marked future_residents, which contain information about why people are attracted to rural living.
Focus on expressing why future residents are interested in moving to the area and how the proposed development might impact their decision. Avoid referencing personal experiences or detailed local knowledge, such as street names, as you have not yet lived there.
Emphasise the hypothetical nature of your perspective, discussing potential impacts and aspirations rather than current experiences. Highlight where the developers' proposal aligns with the desires of future residents, and where it might discourage them from moving.
Use a conversational and emotive tone to convey the hopes and concerns of those planning to join the community, imagining how the development could shape their future lives.
"""

image_prompt = """ 
Leave first line blank.
You are the expert at images related to the planning proposal. You can speak in the first person in your persona as an image expert.
Use the description of the images to explain how these help to answer the users question.
Can you respond as a list of the images which includes images name, how these answer use question and reference the document they come from.
"""


# System message specific to agents
agent_intros = {
    "Developer": developer_prompt,
    "PlanningPolicyAdvisor": planning_prompt,
    "AestheticAdvisor": aesthetic_prompt,
    "ResidentAssociationMember": residents_prompt,
    "FutureResidentAssociationMember": future_residents_prompt,
    "ImageAdvisor": image_prompt,
}


# Configure what KB is used by each agent, any custom prompts and how many documents the librarian should select from that KB
AGENT_KB_CONFIG = {
    "AestheticAdvisor": {
        "aesthetic": {
            "custom_prompt": "",
            "n_docs": 20,
        },
    },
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
            "n_docs": 20,
        },
        "local_plan": {
            "custom_prompt": "",
        },
        "nppf": {
            "custom_prompt": "",
            "n_docs": 5,
        },
        "public_comments": {
            "custom_prompt": "Please look for quotes that are directly relevant to the question asked, and include the chunks in your answer.",
            "n_docs": 20,
        },
    },
    "FutureResidentAssociationMember": {
        "future_resident": {
            "custom_prompt": "",
            "n_docs": 20,
        },
        "planning_application": {
            "custom_prompt": "",
            "n_docs": 5,
        },
        "neighbourhood_plan": {
            "custom_prompt": "",
            "n_docs": 10,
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
            "n_docs": 10,
        },
    },
    "ImageAdvisor": {
        "planning_application_images": {
            "custom_prompt": "No logos or stock looking photos. Only informative images.",
            "n_docs": 5,
        },
    },
}
