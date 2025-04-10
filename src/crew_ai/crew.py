from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from dotenv import load_dotenv
import os

load_dotenv()

@CrewBase
class CrewAi():
    """CrewAi crew"""
    
    # Add explicit LLM configuration
    def __init__(self):
        self.llm = LLM(
            model='azure/gpt-4o',
            api_key=os.getenv('AZURE_API_KEY'),
            base_url=os.getenv('AZURE_API_BASE'),
            api_version=os.getenv('AZURE_API_VERSION'),
            temperature=0.1,
        )

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def project_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['project_manager'],
            verbose=True,
            llm=self.llm 
        )

    @agent
    def business_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['business_analyst'],
            verbose=True,
            llm=self.llm  
        )
    
    @agent
    def developer(self) -> Agent:
        return Agent(
            config=self.agents_config['developer'],
            verbose=True,
            llm=self.llm  
        )
    
    @agent
    def qa_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['qa_engineer'],
            verbose=True,
            llm=self.llm 
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def gather_requirements(self) -> Task:
        return Task(
            config=self.tasks_config['gather_requirements'],
            verbose=True
        )

    @task
    def write_code(self) -> Task:
        return Task(
            config=self.tasks_config['write_code'],
            verbose=True
        )
    
    @task
    def test_code(self) -> Task:
        return Task(
            config=self.tasks_config['test_code'],
            verbose=True
        )
    
    @task
    def review_and_finalize(self) -> Task:
        return Task(
            config=self.tasks_config['review_and_finalize'],
            verbose=True
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CrewAi crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
