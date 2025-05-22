"""
Get knowledge for each persona agent based off what AGENT_KB_CONFIG in autogen/config.py.

For each agent the AGENT_KB_CONFIG will say what knowledge base and how many documents they should get as their knowledge +
any custom prompts. An librarian agent will take this information and search though the index.md file that contains filepaths
and summaries of the chunked documents, and return filepaths for most relevant documents to answer the users based on the summaries.
The contents of these relevant documents are then returned and concatenated into a single string that in added to that agents prompt
as context to answer the question.

A similar thing can be done for images but this gives them as context to all the persona agents.
"""

import json
import re
import streamlit as st
from .config import llm_config, AGENT_KB_CONFIG
from autogen import AssistantAgent

# Librarian is defined here, to avoid circular imports with agents.py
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

            Based on the summaries, return a list (up to {n_docs}) of the most relevant document file paths to the question.
            Only choose from the paths in the list above. Format your response as a machine readble JSON array without any other text.
            """

        self.custom_librarian_prompts = {}
        self.agent_n_docs = {}
        self.agent_kb_selections = {}

        for agent, kb_data in AGENT_KB_CONFIG.items():
            self.custom_librarian_prompts[agent] = {}
            self.agent_n_docs[agent] = {}
            self.agent_kb_selections[agent] = list(kb_data.keys())

            for kb_name, config in kb_data.items():
                self.custom_librarian_prompts[agent][kb_name] = config.get(
                    "custom_prompt", ""
                )
                self.agent_n_docs[agent][kb_name] = config.get("n_docs", 5)

    def set_librarian_prompt(
        self, agent_name, document_type, prompt_template, n_docs=5
    ):
        """Sets librarian prompt based on agent name and what is set for their knowledge in AGENT_KB_CONFIG."""
        self.custom_librarian_prompts.setdefault(agent_name, {})[document_type] = (
            prompt_template
        )
        self.agent_n_docs.setdefault(agent_name, {})[document_type] = n_docs

    def read_index_file(self, filepath):
        """Reads index md file and returns list of dictionaries with filepaths and summaries of documents
        or descriptions of images."""
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                index_content = file.read()
                pattern = r"^## \[.*?\]\((.*?)\)\n\n(.*?)(?=^## \[|\Z)"
                matches = re.findall(pattern, index_content, re.DOTALL | re.MULTILINE)
                return [
                    {
                        "path": path.strip(),
                        "summary": re.sub(
                            r"^Tags:.*", "", summary, flags=re.IGNORECASE | re.MULTILINE
                        ).strip(),
                    }
                    for path, summary in matches
                ]
        except FileNotFoundError:
            st.error(f"The file '{filepath}' was not found.")
            return []

    def select_context_documents(self, question, document_type, agent_name):
        """Gives librarian specific prompt for agent and returns list of relevant documents for agent to answer the user's question."""
        path_suffix = (
            "images_index.md"
            if agent_name == "ImageAdvisor"
            else f"{document_type}_semantic_chunks/index.md"
        )
        entries = self.read_index_file(
            f"knowledge/{document_type}/{path_suffix}"
            if "images" in document_type
            else f"knowledge/{path_suffix}"
        )

        if not entries:
            return []

        n_docs = self.agent_n_docs.get(agent_name, {}).get(document_type, 5)
        custom_prompt = self.custom_librarian_prompts.get(agent_name, {}).get(
            document_type, ""
        )
        prompt_template = self.default_librarian_prompt + (
            "\n\n" + custom_prompt if custom_prompt else ""
        )

        prompt = prompt_template.format(
            question=question, entries=json.dumps(entries, indent=2), n_docs=n_docs
        )
        messages = [{"role": "user", "content": prompt}]
        response = librarian_agent.generate_reply(
            messages=messages, response_format="json"
        )

        if isinstance(response, dict):
            response = response["content"]

        if response is None:
            st.error(
                "Librarian failed to retrieve relevant documents. Please try again."
            )
            st.stop()

        try:
            response = response.strip().strip("```json").strip("```")
            documents = json.loads(response)
            return documents
        except json.JSONDecodeError:
            st.error("Failed to parse the assistant's response as JSON.")
            st.text(response)

    def concat_context_docs(self, documents, document_type):
        """Concatenates the relevant context documents into a single string."""
        context = ""
        for doc in documents:
            try:
                with open(
                    f"knowledge/{document_type}_semantic_chunks/{doc}",
                    "r",
                    encoding="utf-8",
                ) as file:
                    context += (
                        file.read()
                        + f"\n\n---------- \n\nDocument type: {document_type} \n\n "
                    )
            except FileNotFoundError:
                st.warning(f"The file '{doc}' was not found.")
        return context

    def get_selected_context(self, agent_kb_selections, question, use_images):
        """Retrives context for each agent based on user question and AGENT_KB_CONFIG.

        Returns:
        - agent_context_map (dict): A dictionary mapping agents to a list of context dictionaries,
                                    containing 'knowledge_base' and 'context' keys.
                                    The context for each agent is then fed into their prompt.

        - agent_docs_map (dict): A dictionary mapping agents to a list of summary dictionaries,
                                    containing 'filename' and 'summary' keys.
                                    The filenames and summaries will be displayed in UI for documents
                                    used by that agent.

        - image_data (list): A list of dictionaries for images used by all the agents,
                                containing 'filename' and 'summary' keys.
                                The images and summary (description of images) will be displayed in UI.
                                The summaries will be fed into the agents prompt as context for the question.
                                This is not agent specific."""

        agent_context_map, agent_docs_map, image_data = {}, {}, []

        for agent_name, selected_kbs in agent_kb_selections.items():
            agent_context = []

            for kb in selected_kbs:
                documents = self.select_context_documents(question, kb, agent_name)

                if not documents:
                    continue

                if "images" not in kb:
                    context = self.concat_context_docs(documents, kb)

                    # Add the context for this knowledge base and agent
                    agent_context.append({"knowledge_base": kb, "context": context})

                    index_entries = self.read_index_file(
                        f"knowledge/{kb}_semantic_chunks/index.md"
                    )
                    summaries = {
                        entry["path"]: entry["summary"] for entry in index_entries
                    }

                    # Attach summary for each document
                    metadata = [
                        {
                            "filename": f"{kb}_semantic_chunks/{doc}",
                            "summary": summaries.get(doc, "No summary available."),
                        }
                        for doc in documents
                    ]
                    agent_docs_map.setdefault(agent_name, []).extend(metadata)

                elif use_images:
                    index_entries = self.read_index_file(
                        f"knowledge/{kb}/images_index.md"
                    )
                    summaries = {
                        entry["path"]: entry["summary"] for entry in index_entries
                    }

                    image_data = [
                        {
                            "filename": doc,
                            "summary": summaries.get(doc, "No summary available."),
                        }
                        for doc in documents
                    ]

                else:
                    agent_context.append({"knowledge_base": kb, "context": ""})

            if agent_name == "ImageAdvisor":
                continue
            agent_context_map[agent_name] = agent_context

        return agent_context_map, agent_docs_map, image_data
