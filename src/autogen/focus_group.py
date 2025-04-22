import streamlit as st
import json
from autogen import UserProxyAgent
from src.autogen.agents import (
    librarian_agent,
    chunking_agent,
    moderator_agent,
)
from src.autogen.group_chat_manager import manager


class FocusGroup:
    def __init__(self):
        self.user = UserProxyAgent(
            name="User",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=5,
            system_message="The user who started the group discussion.",
            default_auto_reply="Reply `TERMINATE` if the task is done.",
            is_termination_msg=lambda x: "TERMINATE" in x.get("content", ""),
            code_execution_config={"use_docker": False},
        )

    def get_context_documents(self, question: str):
        # Read index.md
        try:
            with open(
                "knowledge/markdown_semantic_chunks/index.md", "r", encoding="utf-8"
            ) as file:
                index_content = file.read()
        except FileNotFoundError:
            st.error("The file 'index.md' was not found.")
            return

        # Construct prompt
        prompt = f"""
            User Question: {question}

            Please read the following content from index.md:

            {index_content}

            Based on the above content, return a Python list of document links that seem most relevant to the question. Pick 5 at most. Format your response as a machine readble JSON array without any other text.
            """

        # Process response synchronously
        messages = [{"role": "user", "content": prompt}]
        response = librarian_agent.generate_reply(
            messages=messages, sender=self.user, response_format="json"
        )

        type_ = type(response)
        st.warning(f"type: {type_}")
        if isinstance(response, dict):
            response = response["content"]

        try:
            response = response.strip().strip("```json").strip("```")
            documents = json.loads(response)
            st.warning("Relevant Documents:")
            st.write(documents)
            return documents
        except json.JSONDecodeError:
            st.error("Failed to parse the assistant's response as JSON.")
            st.text(response)

    def get_context_chunks(self, question: str, documents: list):
        context = ""

        for doc in documents:
            st.warning(f"Chunking: {doc}")

            try:
                with open(
                    f"knowledge/markdown_semantic_chunks/{doc}", "r", encoding="utf-8"
                ) as file:
                    doc_content = file.read()
            except FileNotFoundError:
                st.error(f"The file '{doc}' was not found.")
                continue

            # Construct prompt
            prompt = f"""
                User Question: {question}

                Please read the following content from {doc}:

                {doc_content}

                Based on the above content, return a breif summary of the overall nature and context of the document (around 100 words), plus about 600 words of direct quotes from sections that are relevant to the question.
                """

            # Process response synchronously
            messages = [{"role": "user", "content": prompt}]
            response = chunking_agent.generate_reply(
                messages=messages, sender=self.user
            )

            if isinstance(response, dict):
                response = response["content"]

            reply_content = response.strip()
            try:
                context = json.loads(reply_content)
                st.markdown("### context")
                st.write(context)

            except json.JSONDecodeError:
                st.error("Failed to parse the assistant's response as JSON.")
                st.text(reply_content)

    def get_context(self, question: str):
        documents = self.get_context_documents(question)
        context = self.get_context_chunks(question, documents)
        return context

    def run_chat(self, question: str):
        st.markdown("### Chat responses:")
        if question:
            if "chat_initiated" not in st.session_state:
                st.session_state.chat_initiated = False
                if not st.session_state.chat_initiated:
                    moderator_agent.initiate_chat(
                        manager,
                        message=question,
                    )
                    st.session_state.chat_initiated = True
