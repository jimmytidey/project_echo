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

    pdf_paths = [
        "Green Belt Assessment Part 1 2015.pdf",
        "Local Plan Policy 2017-2018.pdf",
        "NPPF_December_2024.pdf",
        "Tandridge Core Strategy.pdf",
        "Tandridge Economic Needs Assessment Update 2017.pdf",
        "Tandridge local plan policies.pdf",
        "Tandridge Retail Leisure Study Update 2018.pdf",
    ]
    PDF_ks = PDFKnowledgeSource(file_paths=pdf_paths)

    txt_paths = ["newspaper_article.txt"]

    TXT_ks = TextFileKnowledgeSource(file_paths=txt_paths)

    developer_paths = [
        "planning_statment-developer_mitigations.md",
        "landscape_and_visual_impact_assessment_by_location.md",
        "transport_assessment_by_location.md",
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
    def long_time_resident(self) -> Agent:
        return Agent(config=self.agents_config["long_time_resident"], llm=self.llm)

    @agent
    def young_family_resident(self) -> Agent:
        return Agent(
            config=self.agents_config["young_family_resident"],
            llm=self.llm,
        )

    @agent
    def task_distributer(self) -> Agent:
        return Agent(
            config=self.agents_config["task_distributer"],
            llm=self.llm,
            allow_delegation=True,
        )

    @agent
    def developer(self) -> Agent:
        return Agent(
            config=self.agents_config["developer"],
            llm=self.llm,
        )

    @agent
    def planning_policy_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["planning_policy_advisor"],
            llm=self.llm,
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def gather_responses(self) -> Task:
        return Task(
            config=self.tasks_config["gather_responses"],
        )

    @task
    def application_expertise(self) -> Task:
        return Task(
            config=self.tasks_config["application_expertise"],
            knowledge_sources=[self.developer_ks],
        )

    @task
    def policy_expertise(self) -> Task:
        return Task(
            config=self.tasks_config["policy_expertise"],
            knowledge_sources=[self.developer_ks],
        )

    @task
    def feedback_response(self) -> Task:
        return Task(
            config=self.tasks_config["feedback_response"],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CrewAi crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            knowledge_sources=[self.PDF_ks, self.TXT_ks],
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
