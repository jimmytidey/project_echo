import json
import streamlit as st
from src.autogen.agents import librarian_agent


class Context:
    def select_context_documents(self, question: str, document_type):
        # Read index.md
        try:
            with open(
                f"knowledge/{document_type}_semantic_chunks/index.md",
                "r",
                encoding="utf-8",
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

        messages = [{"role": "user", "content": prompt}]
        response = librarian_agent.generate_reply(
            messages=messages, response_format="json"
        )

        type_ = type(response)

        if isinstance(response, dict):
            response = response["content"]

        try:
            response = response.strip().strip("```json").strip("```")
            documents = json.loads(response)
            # st.markdown("Relevant Documents:")
            # st.markdown(documents)
            return documents
        except json.JSONDecodeError:
            st.error("Failed to parse the assistant's response as JSON.")
            st.text(response)

    def concat_context_docs(self, documents: list, document_type):
        context = ""

        for doc in documents:
            try:
                with open(
                    f"knowledge/{document_type}_semantic_chunks/{doc}",
                    "r",
                    encoding="utf-8",
                ) as file:
                    doc_content = file.read()
                    context += doc_content + "\n\n \n\n"
            except FileNotFoundError:
                st.error(f"The file '{doc}' was not found.")
                continue

        return context

    def get_context(self, question: str, document_type):
        documents = self.select_context_documents(question, document_type)
        context = self.concat_context_docs(documents, document_type)
        return context
