# tools/message_user.py

import chainlit as cl
from crewai.tools import tool
from crewai.tools import BaseTool
from chainlit import run_sync

def ask_user(question: str) -> str:
    human_response  = run_sync(cl.AskUserMessage(content=f"{question}").send())
    if human_response:
        return human_response["output"]

class HumanInputContextTool(BaseTool):
    name: str = "Ask user a question follow up questions to get additonal context"
    description: str = "Use this tool to ask follow-up questions to the human in case additional context is needed"
    
    def _run(self, question: str) -> str:
        return ask_user(question)

message_user = HumanInputContextTool()