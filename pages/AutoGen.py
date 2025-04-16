import time
import os
import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from typing import Union, Literal
import autogen
from autogen import AssistantAgent, UserProxyAgent, Agent
import random
import uuid


# Configure the Azure OpenAI model used for this prototype
llm_config = {
    "cache_seed": 42,
    "config_list": [
        {
            "model": os.getenv("AZURE_MODEL_NAME"),
            "api_key": os.getenv("AZURE_API_KEY"),
            "base_url": os.getenv("AZURE_API_BASE"),
            "api_type": "azure",
            "api_version": os.getenv("AZURE_API_VERSION")
        }
    ]
}


# Import the knowledge base
with open('./knowledge/participant_web_comments.md', 'r', encoding='utf-8') as f:
    resident_knowledge = f.read()

with open('./knowledge/research_new_town_future_residents_summary_expanded.md', 'r', encoding='utf-8') as f:
    future_resident_knowledge = f.read()

with open('./knowledge/policy_NPPF_summary.md', 'r', encoding='utf-8') as f:
    national_policy_knowledge = f.read()

local_policy_paths = [
        "policy_smallfield_neighbourhood_plan_summary.md",
        "policy_tandridge_core_strategy_summary.md",
        "policy_tandridge_green_belt_assessment_summary.md",
        "policy_tandridge_HELAA_summary.md",
        "policy_tandridge_local_plan_policies_summary.md",
]

local_policies = []
for doc in local_policy_paths:
    with open('./knowledge/' + doc, 'r', encoding='utf-8') as f:
        document = f.read()
    local_policies.append(document)

developer_paths = [
        "developer_affordable_housing_summary.md",
        "developer_design_code_summary.md",
        "developer_environment_assessment_summary.md",
        "developer_landscape_visual_impact_statement_summary.md",
        "developer_planning_statement_summary.md",
        "developer_sustainability_statement_summary.md",
        "developer_transport_assessment_summary.md",
]

developer_docs = []
for doc in developer_paths:
    with open('./knowledge/' + doc, 'r', encoding='utf-8') as f:
        document = f.read()
    developer_docs.append(document)


# setup page title and description
st.set_page_config(page_title="Virtual Focus Group", page_icon="🤖", layout="wide")
with stylable_container(
        key="outer_container",
        css_styles="""
            {
                border: 2px solid rgba(49, 51, 63, 0.2);
                border-radius: 0.5rem;
                padding: calc(1em - 1px);
                box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19);
            }
            """,
    ):

    st.markdown("<h4 style='text-align: center; '>Virtual Focus Group</h4>", unsafe_allow_html=True)
    st.markdown("<h6 style='text-align: center; '>The focus group consists of a moderator and a group of personas (developer, planning policy advisor, local government representative, current and future resident association representatives). <br><br> The moderator will guide the discussion, while the personas will provide feedback. The discussion will last for 15 rounds unless terminated earlier by the agents.</h6>", unsafe_allow_html=True)


class CustomGroupChatManager(autogen.GroupChatManager):
    def _process_received_message(self, message, sender, silent):
        formatted_message = ""  # Initialize formatted_message as an empty string

        with stylable_container(
            key="container_with_borders" + str(uuid.uuid4()),
            css_styles="""
                {
                    border: 1px solid rgba(49, 51, 63, 0.2);
                    border-radius: 0.5rem;
                    padding: calc(1em - 1px);
                    box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19);
                }
                """,
        ):
            
            # Handle the case when message is a dictionary
            if isinstance(message, dict):
                if 'content' in message and message['content'].strip():
                    formatted_message = f"**{sender.name}**: {message['content']}"
                    st.session_state.setdefault("displayed_messages", []).append(message['content'])
                else:
                    return super()._process_received_message(message, sender, silent)
            # Handle the case when message is a string
            elif isinstance(message, str) and message.strip():
                formatted_message = f"**{sender.name}**: {message}"
                st.session_state.setdefault("displayed_messages", []).append(message)
            else:
                return super()._process_received_message(message, sender, silent)
        
            # Only format and display the message if the sender is not the manager
            if sender != manager and formatted_message:
                with st.chat_message(sender.name):
                    st.markdown(formatted_message + "\n")
                    time.sleep(2)

        filename = "./output/Autogen_Chat_Summary.md"
        
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(formatted_message + "\n")
        return super()._process_received_message(message, sender, silent)


class CustomGroupChat(autogen.GroupChat):
    @staticmethod
    def custom_speaker_selection_func(last_speaker: Agent, groupchat: autogen.GroupChat) -> Union[Agent, Literal['auto', 'manual', 'random', 'round_robin'], None]:
        if last_speaker == moderator_agent:
            return random.choice(personas_agents)
        else:
            return random.choice([moderator_agent] + personas_agents)
    select_speaker_message_template = """You are in a focus group. The following roles are available:
                {roles}.
                Read the following conversation.
                Then select the next role from {agentlist} to play. 
                Only return the role.
                DO NOT choose the previous role as the next role at any circumstance.
                """

# Define the Agents we want to participate in the group chat
developer = AssistantAgent(
        name="Developer",
        system_message=f"""
        You are an expert on the new proposed development and have insight into the evidence based research. You are neutral but rely solely on the facts. 
        You have planned responses in Summary of Developer Responses to Resident Concerns to give to partipants if any of those topics are raised.
        
        You respond to the users question based on evidence.
        Write it so the words are coming from the developer.
        Do not use more than 150 words.

        Here is the background information available to you:
        {developer_docs}
        """,
        llm_config=llm_config,
        human_input_mode="NEVER",
        #max_consecutive_auto_reply=1,
        description="Developer provides expert knowledge and useful insights on the planning application."
    )

planning_policy_advisor = AssistantAgent(
        name="PlanningPolicyAdvisor",
        system_message=f"""
        You are an expert on national planing policy this includes the NPPF (national planning policy framework) documents.
        You are neutral but rely solely on the facts.
        
        The planning policy advisors response to users question against the national polcies, these can be found in NPPF summary.
        Write it so the words are coming from the planning policy advisor.
        Do not use more than 150 words.

        Here is the symmary of NPPF:
        {national_policy_knowledge}
        """,
        llm_config=llm_config,
        human_input_mode="NEVER",
        #max_consecutive_auto_reply=1,
        description="Planning Policy Advisor provides expert knowledge and useful insights into the national policies in relation to the planning application."
    )

local_government_representative = AssistantAgent(
        name="LocalGovernmentRepresentative",
        system_message=f"""
        You are a representative from the council with expert knowledge in local policies and local planning policies, this is included in the policy smallfield and policy tandridge summary documents.
        You are neutral but rely solely on the facts.
       
        You Answer questions against the local polcies, these can be found in policy tandridge or smallfield summary documents. No reason to comment on national policies (NPPF).
        The local government rep's response to users question against the local polcies.
        Write it so the words are coming from the local government rep.
        Do not use more than 150 words.

        Here are summaries of local planning policies:
        {local_policies}
        """,
        llm_config=llm_config,
        human_input_mode="NEVER",
        #max_consecutive_auto_reply=1,
        description="Provides expert knowledge and useful insights into the local policies in relation to the planning application."
    )

resident_association_member = AssistantAgent(
        name="ResidentAssociationMember",
        system_message=f"""
        Imagine you are representing the Smallfields residents association and commenting on the proposed planning changes.
        Please provide comments in the style of a local resident considering a planning development in your area.
        Write in the informal style of a local resident with low familiarity with planning policy issues. Keep your comments to 150 words.

        You live in the village of Smallfield. You are representing a variety of people who live in Smallfields.
        Think of both people renting and owning their property.
        Think of variety of people - young people, families, professionals, retirees.

        Here is background information available to you:
        {resident_knowledge}

        """,
        llm_config=llm_config,
        human_input_mode="NEVER",
        #max_consecutive_auto_reply=1,
        description="Represents the Smallfields residents association and comments on the proposed planning changes."
)

future_resident_association_member = AssistantAgent(
        name="FutureResidentAssociationMember",
        system_message=f"""
        Please provide comments on the planning development in in the style of someone planning to move to Smallfield.
        Write in the informal style of a potential future resident with low familiarity with planning policy issues. Keep your comments to 150 words.

        You plan to move to the village of Smallfield. You are representing a variety of people who plan to move to Smallfields.
        You should represent both people planning to rent and own their property.
        You should represent a variety of people - young people, families, professionals, retirees.

        Here is background information available to you:
        {future_resident_knowledge}
        """,
        llm_config=llm_config,
        human_input_mode="NEVER",
        #max_consecutive_auto_reply=1,
        description="Represents a variety of people who plan to move to Smallfield"
)

personas_agents = [developer, planning_policy_advisor, local_government_representative, resident_association_member, future_resident_association_member]

# The AI agent assistant corresponds to the configuration file and adds a cache. 
# The role of the configuration is to give the agent a powerful "brain" and cache memory.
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

# User proxy agent can simulate human behavior, and you can set whether human intervention occurs. 
user_proxy = UserProxyAgent(
    name="Admin",
    human_input_mode= "NEVER",
    system_message="Human Admin for the Focus Group.",
    max_consecutive_auto_reply=5,
    default_auto_reply="Reply `TERMINATE` if the task is done.",
    is_termination_msg=lambda x: True if "TERMINATE" in x.get("content") else False,
    code_execution_config={"use_docker":False}
)


groupchat = CustomGroupChat(
    agents=[user_proxy, moderator_agent] + personas_agents, 
    messages=[], 
    speaker_selection_method=CustomGroupChat.custom_speaker_selection_func,
    #speaker_selection_method="random",
    #speaker_selection_method="round_robin",
    max_round=15, 
    select_speaker_message_template=CustomGroupChat.select_speaker_message_template
)

manager = CustomGroupChatManager(groupchat=groupchat, llm_config=llm_config)


with stylable_container(
        key="chat_container",
        css_styles="""
            {
                border: 2px solid rgba(49, 51, 63, 0.2);
                border-radius: 0.5rem;
                padding: calc(1em - 1px);
                box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19);
            }
            """,
    ):
    with st.container(height=800):
        user_input = st.text_area("Question:")
        with stylable_container(
            key="green_button2",
            css_styles="""
                button {
                    box-shadow: 2px 0 7px 0 grey;
                }
                """,
        ): 
            kickoff = st.button("Start Group Chat")
        
        if kickoff:
            if "chat_initiated" not in st.session_state:
                st.session_state.chat_initiated = False
                if not st.session_state.chat_initiated:
                    moderator_agent.initiate_chat(
                        manager,
                        message=user_input,
                    )
                    st.session_state.chat_initiated = True


    st.stop()
