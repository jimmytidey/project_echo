"""Combines all the agents, tasks and knowledge to make up the crew."""

import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from dotenv import load_dotenv
from src.crew_ai.crew_context import CrewContext


@CrewBase
class CrewAi:
    # Add explicit LLM configuration
    def __init__(self, question):
        load_dotenv()

        self.llm = LLM(
            model="azure/" + os.getenv("AZURE_MODEL_NAME"),
            api_key=os.getenv("AZURE_API_KEY"),
            base_url=os.getenv("AZURE_API_BASE"),
            api_version=os.getenv("AZURE_API_VERSION"),
            temperature=0.1,
        )

        crew_context = CrewContext()
        self.planning_ks = crew_context.get_knowledge(
            question, document_type="planning_application"
        )
        self.public_ks = crew_context.get_knowledge(
            question, document_type="public_comments"
        )
        self.future_ks = crew_context.get_knowledge(
            question, document_type="future_resident"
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

    # @agent
    # def Future_Resident_Association_Member(self) -> Agent:
    #     return Agent(
    #         config=self.agents_config["Future_Resident_Association_Member"],
    #         llm=self.llm,
    #     )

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

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task

    @task
    def Resident_Association_Member_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["association_expertise"], knowledge=self.public_ks
        )

    # @task
    # def Future_Resident_Association_Member_Expertise(self) -> Task:
    #     return Task(
    #         config=self.tasks_config["future_association_expertise"],
    #         knowledge=self.future_ks,
    #     )

    @task
    def Developer_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["application_expertise"],
            knowledge=self.planning_ks,
        )

    @task
    def Planning_Policy_Advisor_Expertise(self) -> Task:
        return Task(
            config=self.tasks_config["policy_expertise"], knowledge=self.planning_ks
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
