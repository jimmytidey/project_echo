from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from dotenv import load_dotenv
from crewai.knowledge.source.pdf_knowledge_source import PDFKnowledgeSource
from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource
import os

load_dotenv()


@CrewBase
class CrewAi:
    """CrewAi crew"""

    resident_paths = ["participant_web_comments.md"]
    resident_ks = TextFileKnowledgeSource(file_paths=resident_paths)

    future_resident_paths = ["research_new_town_future_residents_summary_expanded.md"]
    future_resident_ks = TextFileKnowledgeSource(file_paths=future_resident_paths)

    policy_paths = [
        "policy_NPPF_summary.md",
    ]

    policy_ks = TextFileKnowledgeSource(file_paths=policy_paths)

    local_policy_paths = [
        "policy_smallfield_neighbourhood_plan_summary.md",
        "policy_tandridge_core_strategy_summary.md",
        "policy_tandridge_green_belt_assessment_summary.md",
        "policy_tandridge_HELAA_summary.md",
        "policy_tandridge_local_plan_policies_summary.md",
    ]

    local_policy_ks = TextFileKnowledgeSource(file_paths=local_policy_paths)

    developer_paths = [
        "developer_affordable_housing_summary.md",
        "developer_design_code_summary.md",
        "developer_environment_assessment_summary.md",
        "developer_landscape_visual_impact_statement_summary.md",
        "developer_planning_statement_summary.md",
        "developer_sustainability_statement_summary.md",
        "developer_transport_assessment_summary.md",
    ]

    developer_ks = TextFileKnowledgeSource(file_paths=developer_paths)

    # Add explicit LLM configuration
    def __init__(self):
        self.llm = LLM(
            model="azure/gpt-4o",
            api_key=os.getenv("AZURE_API_KEY"),
            base_url=os.getenv("AZURE_API_BASE"),
            api_version=os.getenv("AZURE_API_VERSION"),
            temperature=0.1,
        )

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools

    @agent
    def Resident_Association_Member(self) -> Agent:
        return Agent(
            config=self.agents_config["Resident_Association_Member"],
            llm=self.llm,
        )

    @agent
    def Future_Resident_Association_Member(self) -> Agent:
        return Agent(
            config=self.agents_config["Future_Resident_Association_Member"],
            llm=self.llm,
        )

    @agent
    def Developer(self) -> Agent:
        return Agent(
            config=self.agents_config["Developer"],
            llm=self.llm,
        )

    @agent
    def Planning_Policy_Advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["Planning_Policy_Advisor"],
            llm=self.llm,
        )

    @agent
    def Local_Government_Representative(self) -> Agent:
        return Agent(
            config=self.agents_config["Local_Government_Representative"],
            llm=self.llm,
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task

    @task
    def Resident_Association_Member_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["association_expertise"],
            knowledge_sources=[self.resident_ks],
        )

    @task
    def Future_Resident_Association_Member_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["future_association_expertise"],
            knowledge_sources=[self.resident_ks],
        )

    @task
    def Developer_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["application_expertise"],
            knowledge_sources=[self.developer_ks],
        )

    @task
    def Planning_Policy_Advisor_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["policy_expertise"],
            knowledge_sources=[self.policy_ks],
        )

    @task
    def Local_Government_Representative_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["local_government_expertise"],
            knowledge_sources=[self.local_policy_ks],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CrewAi crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
