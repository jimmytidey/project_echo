"""
Minimal Chainlit + CrewAI librarian
- Asks the user for a document type and a topic/question
- Reads knowledge/{document_type}_semantic_chunks/index.md
- Uses a CrewAI Agent to pick up to 5 relevant file paths

Run:
  pip install chainlit crewai python-dotenv
  export OPENAI_API_KEY=...
  chainlit run app.py
"""

from pathlib import Path
import re, json
import chainlit as cl
from crewai import Agent, Task, Crew, Process, LLM


def parse_index(document_type: str):
    p = Path(f"knowledge/{document_type}_semantic_chunks/index.md")
    text = p.read_text(encoding="utf-8")
    pattern = r"^## \[.*?\]\((.*?)\)\s*\n\n(.*?)(?=^## \[|\Z)"
    matches = re.findall(pattern, text, re.DOTALL | re.MULTILINE)
    entries = []
    for path, raw in matches:
        summary = re.sub(r"^Tags:.*", "", raw, flags=re.IGNORECASE | re.MULTILINE).strip()
        entries.append({"path": path.strip(), "summary": summary})
    return entries


@cl.on_chat_start
async def start():
    doc_type = await cl.AskUserMessage("Document type (e.g., architecture)?", timeout=600).send()
    if not doc_type:
        await cl.Message("No document type provided.").send()
        return

    question = await cl.AskUserMessage("What topic or question?", timeout=600).send()
    if not question:
        await cl.Message("No topic provided.").send()
        return

    try:
        entries = parse_index(doc_type)
    except Exception as e:
        await cl.Message(f"Couldn't read index.md for '{doc_type}': {e}").send()
        return

    llm = LLM(model="gpt-4o-mini")
    librarian = Agent(
        role="Librarian",
        goal="Select relevant documents.",
        backstory="Expert at matching questions to document summaries.",
        llm=llm,
        allow_delegation=False,
    )

    desc = (
        f"User Question: {question}\n\n"
        f"Documents (path + summary):\n{json.dumps(entries, ensure_ascii=False)}\n\n"
        "Return up to 5 relevant file paths from the list, as a JSON array of strings only."
    )

    task = Task(
        description=desc,
        expected_output="JSON array of up to 5 file path strings.",
        agent=librarian,
    )

    crew = Crew(agents=[librarian], tasks=[task], process=Process.sequential)
    result = await cl.make_async(crew.kickoff)()

    try:
        paths = json.loads(result)
    except Exception:
        m = re.search(r"\[(?:\s*\".*?\"\s*,?)+\]", result or "", re.DOTALL)
        paths = json.loads(m.group(0)) if m else []

    if not isinstance(paths, list):
        paths = []

    paths = paths[:5]
    if paths:
        await cl.Message("Selected files:\n" + "\n".join(f"- {p}" for p in paths)).send()
    else:
        await cl.Message("No matching files returned.").send()
