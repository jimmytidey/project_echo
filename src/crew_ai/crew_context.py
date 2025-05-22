"""Get context for experts in crewai panel to answer question.

For each knowledge base fed into get_knowledge, librarian agent will find the relevant documents to answer the users question
and concatenate these chunks together to be fed into agents knowledge as a StringKnowledgeSource."""

import re
import os
import json
import streamlit as st
from dotenv import load_dotenv
from crewai import Agent, Crew, Task, LLM
from crewai.knowledge.source.string_knowledge_source import StringKnowledgeSource


class CrewContext:
    # Add explicit LLM configuration
    def __init__(self):
        load_dotenv()

        self.llm = LLM(
            model="azure/" + os.getenv("AZURE_MODEL_NAME"),
            api_key=os.getenv("AZURE_API_KEY"),
            base_url=os.getenv("AZURE_API_BASE"),
            api_version=os.getenv("AZURE_API_VERSION"),
            temperature=0.1,
        )

    def select_context_documents(self, question: str, document_type: str):
        """Using crewai a librarian agent will select the relavent documents based on users question and return a list of filepaths."""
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

        librarian = Agent(
            role="Librarian",
            goal="Select relevant documents based on a user's question.",
            backstory="You are an expert at selecting relevant documents based on a user's question and provided content.",
            llm=self.llm,
        )

        context_task = Task(
            description=f"""
                User Question: {question}

                    Below is a list of documents and their summaries:
                    {json.dumps(entries, indent=2)}

                    Based on the summaries, return a list (up to 5) of the most relevant document file paths to the question. Only choose from the paths in the list above.
            """,
            expected_output="""
                A list (up to 5) of the most relevant document file paths to the question. Format your response as a machine readble JSON array without any other text.
            """,
            agent=librarian,
        )

        crew = Crew(agents=[librarian], tasks=[context_task], verbose=True)

        crew.kickoff()

        output = context_task.output.raw
        documents = json.loads(output)

        return documents

    def concat_context_docs(self, documents: list, document_type):
        """Concatenates the relevant context documents into a single string."""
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

    def get_knowledge(self, question: str, document_type):
        """Retrieves relevant documents to answer users for a specific knowledge base and returns this knowledge as a single
        StringKnowledgeSource to be used in crewai by an agent."""
        documents = self.select_context_documents(question, document_type)
        context = self.concat_context_docs(documents, document_type)

        return StringKnowledgeSource(content=context)
