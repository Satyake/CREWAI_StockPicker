from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import SerperDevTool
from typing import List
from pydantic import BaseModel
from .tools.push_tool import PushNotificationTool

class TrendingCompany(BaseModel):
    """A company that is in the news and attracting attention"""
    name: str
    """ Company Name"""
    ticker: str
    """ Stock Ticker Symbol"""
    reason: str
    """ Your reason for why the company is trending"""

class TrendingCompanyList(BaseModel):
    """list of trending companies"""
    companies: list[TrendingCompany]



class TrendingCompanyResearch(BaseModel):
    """Detailed research on a company"""
    name: str
    """ Company Name"""
    market_position: str
    """Current market position """
    future_outlook: str
    """ Future outlook and growth prospects"""
    investment_potential: str
    """ Investment potential and suitability for investment"""

class TrendingCompanyResearchList(BaseModel):
    """list of trending companies"""
    companies: list[TrendingCompanyResearch]



@CrewBase
class Stockpicker():
    """Stockpicker crew"""

    agents_config= 'config/agents.yaml'
    tasks_config='config/tasks.yaml'

    
    @agent
    def trending_company_finder(self) -> Agent:
        return Agent(config=self.agents_config['trending_company_finder'],
                     tools=[SerperDevTool()])
    
    @agent
    def financial_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_researcher']
        )
    @agent
    def stock_picker(self) -> Agent:
        return Agent(
            config=self.agents_config['stock_picker'],
            tools=[PushNotificationTool()]
        )
    

    @task
    def find_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config['find_trending_companies'],
            output_pydantic=TrendingCompanyList
        )
    
    @task
    def research_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config['research_trending_companies'],
            output_pydantic=TrendingCompanyResearchList
        )
    @task
    def pick_best_company(self) -> Task:
        return Task(
            config=self.tasks_config['pick_best_company']
        )
    
    @crew
    def crew(self) ->Crew:
        """create the manager crew"""
        manager=Agent(
            config=self.agents_config['manager'],
            allow_delegation=True
        )

        crew=Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            verbose=True,
            manager_agent=manager
        )
        return crew

   