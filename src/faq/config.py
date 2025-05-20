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
