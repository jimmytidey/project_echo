import os
from typing import List, Dict
from openai import AzureOpenAI
from dotenv import load_dotenv
from .faq_context import FAQContext

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_API_KEY"),
    api_version=os.getenv("AZURE_API_VERSION"),
    base_url=os.getenv("AZURE_API_BASE"),
)

AZURE_MODEL_NAME = os.getenv("AZURE_MODEL_NAME")

chat_history: List[Dict[str, str]] = []


def retrieve_context(user_query: str) -> str:
    faq_context = FAQContext()

    kb_selections = faq_context.kb_selections

    agent_context_map, image_data = faq_context.get_selected_context(
        kb_selections, user_query, use_images=True
    )

    chunks = agent_context_map["Documents"]

    return chunks


def build_messages(user_input: str, context: str) -> List[Dict[str, str]]:
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Only answer using the provided context.",
        }
    ]
    messages.extend(chat_history)
    messages.append(
        {
            "role": "user",
            "content": f"Answer the users question: {user_input}\nKeep responses to less than 200 words.\nEnsure you remain impartial and only provide facts stated in the context.\n\nOnly use this for context:\n{context}",
        }
    )
    return messages


def get_answer(user_input: str) -> str:
    context = retrieve_context(user_input)
    messages = build_messages(user_input, context)

    response = client.chat.completions.create(
        model=os.getenv("AZURE_MODEL_NAME"),
        messages=messages,
        max_tokens=800,
        temperature=0.3,
    )

    reply = response.choices[0].message.content.strip()

    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": reply})

    return reply


def reset_history():
    chat_history.clear()
