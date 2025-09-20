# chainlit_home.py
import asyncio 
from dotenv import load_dotenv
import chainlit as cl
from crewai import Agent, Task, Crew, Process

from tools.message_user import message_user
from tools.kb_search import kb_search

load_dotenv()

interviewer = Agent(
    role="Interviewer",
    goal="Provide information about a new housing development in Smallfield.",
    backstory="You are a housing development expert. Use tools to reply to the user (message_user) and search the knowledge base (kb_search).",
    tools=[message_user, kb_search],
    allow_delegation=False,
    verbose=True,
)

interview_task = Task(
    description=(
        "You answer questions about the new housing development in Smallfield. The question is:  message is: {user_input}.\n\n"
        "You MUST use `message_user` to provide the answer. Answer the questions using the knowledge base - kb_search tool.\n"
        "The knowledge base contains information about the development, always try to use it to answer the question.\n\n"

    ),
    expected_output="A short summary of the information you retrieved from the knowledge base in answer to a question",
    agent=interviewer,
)

crew = Crew(agents=[interviewer], tasks=[interview_task], process=Process.sequential, verbose=True)

@cl.on_chat_start
async def on_chat_start():
    await cl.Message(content="Ask me questions about Smallfield").send()

@cl.on_message
async def on_message(message: cl.Message):
    # This function will be called when user sends their first and subsequent messages
    result = await asyncio.to_thread(lambda: crew.kickoff({'user_input':message.content}))
    await cl.Message(content=str(result)).send()