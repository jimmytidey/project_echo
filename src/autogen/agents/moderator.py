from autogen import AssistantAgent
from src.autogen.config import llm_config


moderator_agent = AssistantAgent(
    name="Moderator",
    system_message=''' 
    Guide the discussion by asking residents questions and ensure balanced participation.
    Do not reply more than once before another group member speaks again.
    You can answer group members questions, but you do not offer additional information.
    Do not offer opinions about the topic or user_input, only moderate the conversation.
    Do not say thank you or the end.''',
    default_auto_reply="Reply `TERMINATE` if the task is done.",
    llm_config=llm_config,
    description="A Focus Group moderator.",
    is_termination_msg=lambda x: True if "TERMINATE" in x.get("content") else False,
    human_input_mode="NEVER",
)
