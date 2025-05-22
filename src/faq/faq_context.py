"""
Get knowledge for FAQ assistant based off what is in KB_CONFIG in faq/config.py.

The KB_CONFIG will say what knowledge bases and how many documents it should get use as its knowledge +
any custom prompts. An librarian agent will take this information and search though the index.md file that contains filepaths
and summaries of the chunked documents, and return filepaths for most relevant documents to answer the users based on the summaries.
The contents of these relevant documents are then returned and concatenated into a single string that in added to the prompt
as context to answer the question.

A similar thing can be done for images.
"""

import json
import re
import os
import streamlit as st
from .config import KB_CONFIG
from openai import AzureOpenAI

client = AzureOpenAI(
    api_key=os.getenv("AZURE_API_KEY"),
    api_version=os.getenv("AZURE_API_VERSION"),
    base_url=os.getenv("AZURE_API_BASE"),
)

AZURE_MODEL_NAME = os.getenv("AZURE_MODEL_NAME")


class FAQContext:
    def __init__(self):
        self.default_librarian_prompt = """
            User Question: {question} (if this doesn't make sense on its own, here are the prior questions: {prior_questions})

            Below is a list of documents and their summaries:
            {entries}

            Based on the summaries, return a list (up to {n_docs}) of the most relevant document file paths to the question.
            Only choose from the paths in the list above. Format your response as a machine readble JSON array without any other text.
            """

        self.custom_librarian_prompts = {}
        self.n_docs = {}
        self.kb_selections = {}

        for group_name, kb_data in KB_CONFIG.items():
            self.custom_librarian_prompts[group_name] = {}
            self.n_docs[group_name] = {}
            self.kb_selections[group_name] = list(kb_data.keys())

            for kb_name, config in kb_data.items():
                self.custom_librarian_prompts[group_name][kb_name] = config.get(
                    "custom_prompt", ""
                )
                self.n_docs[group_name][kb_name] = config.get("n_docs", 5)

    def set_librarian_prompt(
        self, group_name, document_type, prompt_template, n_docs=5
    ):
        """Sets librarian prompt based on what is set for the knowledge in KB_CONFIG."""
        self.custom_librarian_prompts.setdefault(group_name, {})[document_type] = (
            prompt_template
        )
        self.n_docs.setdefault(group_name, {})[document_type] = n_docs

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

    def select_context_documents(
        self, question, prior_questions, document_type, group_name
    ):
        """Gives librarian specific prompt for documents/images and returns list of relevant documents/images to answer the user's question."""
        path_suffix = (
            "images_index.md"
            if "images" in document_type.lower()
            else f"{document_type}_semantic_chunks/index.md"
        )

        entries = self.read_index_file(
            f"knowledge/{document_type}/{path_suffix}"
            if "images" in document_type.lower()
            else f"knowledge/{path_suffix}"
        )

        if not entries:
            return []

        n_docs = self.n_docs.get(group_name, {}).get(document_type, 5)
        custom_prompt = self.custom_librarian_prompts.get(group_name, {}).get(
            document_type, ""
        )
        prompt_template = self.default_librarian_prompt + (
            "\n\n" + custom_prompt if custom_prompt else ""
        )

        prompt = prompt_template.format(
            question=question,
            prior_questions=prior_questions,
            entries=json.dumps(entries, indent=2),
            n_docs=n_docs,
        )
        response = client.chat.completions.create(
            model=AZURE_MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0,
        )
        content = (
            response.choices[0].message.content.strip().strip("```json").strip("```")
        )
        return json.loads(content)

    def concat_context_docs(self, documents, document_type):
        """Concatenates the context documents into a single string."""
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

    def get_selected_context(
        self, kb_selections, question, prior_questions, use_images
    ):
        """Retrives context based on user question and KB_CONFIG.

        Returns:
        - context_map (dict): A dictionary mapping Documents to a list of context dictionaries,
                                    containing 'knowledge_base' and 'context' keys.
                                    The context for is then fed into the prompt for responding to users question.

        - docs_map (dict): A dictionary mapping Documents to a list of summary dictionaries,
                                    containing 'filename' and 'summary' keys.
                                    The filenames and summaries will be displayed in UI for documents
                                    used to answer the question.

        - image_data (list): A list of dictionaries for images used, containing 'filename' and 'summary' keys.
                                The images and summary (description of images) will be displayed in UI.
                                The summaries will be fed into the response prompt as context for the question.
        """
        context_map, docs_map, image_data = {}, {}, []

        for name, selected_kbs in kb_selections.items():
            kb_context = []

            for kb in selected_kbs:
                documents = self.select_context_documents(
                    question, prior_questions, kb, name
                )

                if not documents:
                    continue

                if "images" not in kb:
                    context = self.concat_context_docs(documents, kb)

                    kb_context.append({"knowledge_base": kb, "context": context})

                    index_entries = self.read_index_file(
                        f"knowledge/{kb}_semantic_chunks/index.md"
                    )
                    summaries = {
                        entry["path"]: entry["summary"] for entry in index_entries
                    }

                    metadata = [
                        {
                            "filename": f"{kb}_semantic_chunks/{doc}",
                            "summary": summaries.get(doc, "No summary available."),
                        }
                        for doc in documents
                    ]
                    docs_map.setdefault(name, []).extend(metadata)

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
                    kb_context.append({"knowledge_base": kb, "context": ""})

            if name == "Images":
                continue
            context_map[name] = kb_context

        return context_map, docs_map, image_data
