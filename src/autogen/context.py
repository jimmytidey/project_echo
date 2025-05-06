import json
import re
import streamlit as st
from .config import llm_config, document_type_map
from autogen import AssistantAgent

librarian_agent = AssistantAgent(
    name="Librarian",
    system_message="You are an assistant that selects relevant documents based on a user's question and provided content.",
    llm_config=llm_config,
    human_input_mode="NEVER",
)


class Context:
    def __init__(self):
        # Define default librarian prompt template
        self.default_librarian_prompt = """
            User Question: {question}

            Below is a list of documents and their summaries:
            {entries}

            Based on the summaries, return a list (up to 5) of the most relevant document file paths to the question. 
            Only choose from the paths in the list above. Format your response as a machine readble JSON array without any other text.
            """

        # Dictionary to store custom prompts for different agent types
        self.custom_librarian_prompts = {}

    def set_librarian_prompt(self, document_type, prompt_template):
        """Set a custom prompt template for a specific document type"""
        self.custom_librarian_prompts[document_type] = prompt_template

    def select_context_documents(self, question: str, document_type):
        # Read index.md
        try:
            with open(
                f"knowledge/{document_type}_semantic_chunks/index.md",
                "r",
                encoding="utf-8",
            ) as file:
                index_content = file.read()

                pattern = r"^## \[.*?\]\((.*?)\)\n\n(.*?)(?=^## \[|\Z)"
                matches = re.findall(pattern, index_content, re.DOTALL | re.MULTILINE)

                entries = []
                for path, raw_summary in matches:
                    summary = re.sub(
                        r"^Tags:.*", "", raw_summary, flags=re.IGNORECASE | re.MULTILINE
                    ).strip()
                    entries.append({"path": path.strip(), "summary": summary})

        except FileNotFoundError:
            st.error("The file 'index.md' was not found.")
            return

        prompt_template = self.custom_librarian_prompts.get(
            document_type, self.default_librarian_prompt
        )

        prompt = prompt_template.format(
            question=question, entries=json.dumps(entries, indent=2)
        )

        messages = [{"role": "user", "content": prompt}]
        response = librarian_agent.generate_reply(
            messages=messages, response_format="json"
        )

        if isinstance(response, dict):
            response = response["content"]

        try:
            response = response.strip().strip("```json").strip("```")
            documents = json.loads(response)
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

        try:
            with open(
                f"knowledge/{document_type}_semantic_chunks/index.md",
                "r",
                encoding="utf-8",
            ) as file:
                index_content = file.read()
                pattern = r"^## \[.*?\]\((.*?)\)\n\n(.*?)(?=^## \[|\Z)"
                matches = re.findall(pattern, index_content, re.DOTALL | re.MULTILINE)

            summaries_by_path = {
                path.strip(): re.sub(
                    r"^Tags:.*", "", summary, flags=re.MULTILINE
                ).strip()
                for path, summary in matches
            }

            metadata = []
            for doc in documents:
                metadata.append(
                    {
                        "filename": doc,
                        "summary": summaries_by_path.get(doc, "No summary available."),
                    }
                )

        except FileNotFoundError:
            st.error("The file 'index.md' was not found.")
            metadata = []

        return context, metadata

    def get_selected_context(self, agent_kb_selections, question):
        unique_kbs = set(
            kb for selections in agent_kb_selections.values() for kb in selections
        )

        kb_context_map = {}
        kb_summary_map = {}

        for kb in unique_kbs:
            documents = self.select_context_documents(question, document_type_map[kb])
            if documents:
                context = self.concat_context_docs(documents, document_type_map[kb])
                kb_context_map[kb] = context
               
                try:
                    with open(
                        f"knowledge/{document_type_map[kb]}_semantic_chunks/index.md",
                        "r",
                        encoding="utf-8",
                    ) as file:
                        index_content = file.read()
                        pattern = r"^## \[.*?\]\((.*?)\)\n\n(.*?)(?=^## \[|\Z)"
                        matches = re.findall(pattern, index_content, re.DOTALL | re.MULTILINE)

                    summaries_by_path = {
                        path.strip(): re.sub(
                            r"^Tags:.*", "", summary, flags=re.MULTILINE
                        ).strip()
                        for path, summary in matches
                    }

                    metadata = []
                    for doc in documents:
                        metadata.append(
                            {
                                "filename": doc,
                                "summary": summaries_by_path.get(doc, "No summary available."),
                            }
                        )
                    kb_summary_map[kb] = metadata

                except FileNotFoundError:
                    st.error(f"The index file for {document_type_map[kb]} was not found.")
                    kb_summary_map[kb] = []
            else:
                kb_context_map[kb] = ""
                kb_summary_map[kb] = []

        agent_docs = {
            agent_name: [doc for kb in selected_kbs for doc in kb_summary_map.get(kb, [])]
            for agent_name, selected_kbs in agent_kb_selections.items()
        }

        return kb_context_map, agent_docs
