"""Configures the knowledge to be used by assistant in FAQ to answer the users question.

Can configure what knowledge bases are used, how many documents and any custom prompts for that knowledge base.
The same can be done for images."""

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
