import json
import re
import streamlit as st
from .config import llm_config, AGENT_KB_CONFIG
from autogen import AssistantAgent
from PIL import Image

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
            self.agent_kb_selections[agent] = []

            for kb_name, config in kb_data.items():
                self.agent_kb_selections[agent].append(kb_name)
                self.custom_librarian_prompts[agent][kb_name] = config.get(
                    "custom_prompt", ""
                )
                self.agent_n_docs[agent][kb_name] = config.get("n_docs", 5)

    def set_librarian_prompt(
        self, agent_name, document_type, prompt_template, n_docs=5
    ):
        if agent_name not in self.custom_librarian_prompts:
            self.custom_librarian_prompts[agent_name] = {}
        self.custom_librarian_prompts[agent_name][document_type] = prompt_template

        if agent_name not in self.agent_n_docs:
            self.agent_n_docs[agent_name] = {}
        self.agent_n_docs[agent_name][document_type] = n_docs

    def select_context_documents(self, question: str, document_type, agent_name):
        # Read index.md
        try:
            if agent_name == "ImageAdvisor":
                filepath = f"knowledge/{document_type}/images_index.md"
            else:
                filepath = f"knowledge/{document_type}_semantic_chunks/index.md"

            with open(
                filepath,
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

        n_docs = (
            self.agent_n_docs.get(agent_name, {}).get(document_type, 5)  # Default to 5
        )

        custom_prompt = self.custom_librarian_prompts.get(agent_name, {}).get(
            document_type, None
        )

        if custom_prompt:
            prompt_template = self.default_librarian_prompt + "\n\n" + custom_prompt
        else:
            prompt_template = self.default_librarian_prompt

        prompt = prompt_template.format(
            question=question, entries=json.dumps(entries, indent=2), n_docs=n_docs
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
                    context += (
                        doc_content
                        + f"\n\n---------- \n\nDocument type: {document_type} \n\n "
                    )
            except FileNotFoundError:
                st.error(f"The file '{doc}' was not found.")
                continue

        return context

    def get_selected_context(self, agent_kb_selections, question, use_images):
        kb_context_map = {}
        agent_docs_map = {}

        for agent_name, selected_kbs in agent_kb_selections.items():
            for kb in selected_kbs:
                documents = self.select_context_documents(question, kb, agent_name)
                if documents and "image" not in kb:
                    image_data = []
                    context = self.concat_context_docs(documents, kb)

                    kb_context_map[kb] = context

                    try:
                        with open(
                            f"knowledge/{kb}_semantic_chunks/index.md",
                            "r",
                            encoding="utf-8",
                        ) as file:
                            index_content = file.read()
                            pattern = r"^## \[.*?\]\((.*?)\)\n\n(.*?)(?=^## \[|\Z)"
                            matches = re.findall(
                                pattern, index_content, re.DOTALL | re.MULTILINE
                            )

                        summaries_by_path = {
                            path.strip(): re.sub(
                                r"^Tags:.*", "", summary, flags=re.MULTILINE
                            ).strip()
                            for path, summary in matches
                        }

                        metadata = [
                            {
                                "filename": f"{kb}_semantic_chunks/{doc}",
                                "summary": summaries_by_path.get(
                                    doc, "No summary available."
                                ),
                            }
                            for doc in documents
                        ]

                        if agent_name not in agent_docs_map:
                            agent_docs_map[agent_name] = []
                        agent_docs_map[agent_name].extend(metadata)

                    except FileNotFoundError:
                        st.error(f"The index file for {kb} was not found.")

                elif "images" in kb and use_images is True:
                    try:
                        with open(
                            f"knowledge/{kb}/images_index.md",
                            "r",
                            encoding="utf-8",
                        ) as file:
                            index_content = file.read()
                            pattern = r"^## \[.*?\]\((.*?)\)\n\n(.*?)(?=^## \[|\Z)"
                            matches = re.findall(
                                pattern, index_content, re.DOTALL | re.MULTILINE
                            )

                        summaries_by_path = {
                            path.strip(): re.sub(
                                r"^Tags:.*", "", summary, flags=re.MULTILINE
                            ).strip()
                            for path, summary in matches
                        }

                        metadata = [
                            {
                                "filename": f"{doc}",
                                "summary": summaries_by_path.get(
                                    doc, "No summary available."
                                ),
                            }
                            for doc in documents
                        ]
                        st.markdown("### 🖼️ Images Used by All Agents")
                        with st.expander("🔍 Image Context Used"):
                            for entry in metadata:
                                st.image(
                                    Image.open("knowledge/" + entry["filename"]),
                                    caption=entry["filename"],
                                )
                                st.markdown(f"**Description:**\n\n{entry['summary']}")
                                st.markdown(
                                    "---"
                                )  # horizontal line to separate entries

                        image_data = metadata

                    except FileNotFoundError:
                        st.error(f"The index file for {kb} was not found.")

                else:
                    kb_context_map[kb] = ""

        return kb_context_map, agent_docs_map, image_data
