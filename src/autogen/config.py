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

gemini_config = {
    "cache_seed": 42,
    "config_list": [
        {
            "model": "gemini-1.5-pro",
            "api_key": os.getenv("GEMINI_API_KEY"),
            "api_type": "google",
        }
    ],
}

chatgpt_config = {
    "config_list": [
        {
            "model": "gpt-4o",  # or "gpt-3.5-turbo"
            "api_key": os.getenv(
                "OPENAI_API_KEY"
            ),  # replace with your actual key or use an env variable
        }
    ]
}
