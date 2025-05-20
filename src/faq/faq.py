import os
import streamlit as st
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


def retrieve_context(user_query: str, use_images) -> tuple[str, List[Dict[str, str]]]:
    faq_context = FAQContext()

    kb_selections = faq_context.kb_selections

    prior_questions = [msg["content"] for msg in chat_history if msg["role"] == "user"]

    agent_context_map, docs_map, image_data = faq_context.get_selected_context(
        kb_selections, user_query, prior_questions, use_images
    )

    st.session_state["faq_image_data"] = image_data
    st.session_state["faq_agent_docs"] = docs_map["Documents"]

    chunks = agent_context_map["Documents"]

    return chunks, image_data


def build_messages(
    user_input: str, context: str, images_data: List[Dict[str, str]], use_images: bool
) -> List[Dict[str, str]]:
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Only answer using the provided context.",
        }
    ]
    images_context = (
        f"\nAnd use the following images descriptions to answer the question and reference the image name: {images_data}."
        if use_images
        else ""
    )
    messages.extend(chat_history)
    messages.append(
        {
            "role": "user",
            "content": f"Answer the users question: {user_input}\nKeep responses to less than 200 words.\nEnsure you remain impartial and only provide facts stated in the context.\n\nOnly use this for context:\n{context}\n{images_context}",
        }
    )
    return messages


def get_answer(user_input: str, use_images: bool) -> str:
    context, images_data = retrieve_context(user_input, use_images)

    messages = build_messages(user_input, context, images_data, use_images)
    response = client.chat.completions.create(
        model=AZURE_MODEL_NAME,
        messages=messages,
        max_tokens=800,
        temperature=0.1,
    )

    reply = response.choices[0].message.content.strip()

    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": reply})

    return reply


def reset_history():
    chat_history.clear()
