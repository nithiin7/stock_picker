from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from pydantic import BaseModel, Field
from typing import List
import logging
import os
from .tools.push_tool import PushNotificationTool
from crewai.memory import LongTermMemory, ShortTermMemory, EntityMemory
from crewai.memory.storage.rag_storage import RAGStorage
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage

logger = logging.getLogger(__name__)

class TrendingCompany(BaseModel):
    """ A company that is in the news and attracting attention """
    name: str = Field(description="Company name")
    ticker: str = Field(description="Stock ticker symbol")
    reason: str = Field(description="Reason this company is trending in the news")

class TrendingCompanyList(BaseModel):
    """ List of multiple trending companies that are in the news """
    companies: List[TrendingCompany] = Field(description="List of companies trending in the news")

class TrendingCompanyResearch(BaseModel):
    """ Detailed research on a company """
    name: str = Field(description="Company name")
    market_position: str = Field(description="Current market position and competitive analysis")
    future_outlook: str = Field(description="Future outlook and growth prospects")
    investment_potential: str = Field(description="Investment potential and suitability for investment")

class TrendingCompanyResearchList(BaseModel):
    """ A list of detailed research on all the companies """
    research_list: List[TrendingCompanyResearch] = Field(description="Comprehensive research on all trending companies")


@CrewBase
class StockPicker():
    """StockPicker crew for AI-powered stock analysis"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    def __init__(self):
        """Initialize the StockPicker crew with proper error handling."""
        try:
            # Ensure output directory exists
            os.makedirs('output', exist_ok=True)
            os.makedirs('memory', exist_ok=True)
            logger.info("StockPicker crew initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize StockPicker crew: {e}")
            raise

    @agent
    def trending_company_finder(self) -> Agent:
        """Create the trending company finder agent."""
        try:
            return Agent(
                config=self.agents_config['trending_company_finder'],
                tools=[SerperDevTool()], 
                memory=True
            )
        except Exception as e:
            logger.error(f"Failed to create trending_company_finder agent: {e}")
            raise
    
    @agent
    def financial_researcher(self) -> Agent:
        """Create the financial researcher agent."""
        try:
            return Agent(
                config=self.agents_config['financial_researcher'], 
                tools=[SerperDevTool()]
            )
        except Exception as e:
            logger.error(f"Failed to create financial_researcher agent: {e}")
            raise

    @agent
    def stock_picker(self) -> Agent:
        """Create the stock picker agent."""
        try:
            return Agent(
                config=self.agents_config['stock_picker'], 
                tools=[PushNotificationTool()], 
                memory=True
            )
        except Exception as e:
            logger.error(f"Failed to create stock_picker agent: {e}")
            raise
    
    @task
    def find_trending_companies(self) -> Task:
        """Create the find trending companies task."""
        try:
            return Task(
                config=self.tasks_config['find_trending_companies'],
                output_pydantic=TrendingCompanyList,
            )
        except Exception as e:
            logger.error(f"Failed to create find_trending_companies task: {e}")
            raise

    @task
    def research_trending_companies(self) -> Task:
        """Create the research trending companies task."""
        try:
            return Task(
                config=self.tasks_config['research_trending_companies'],
                output_pydantic=TrendingCompanyResearchList,
            )
        except Exception as e:
            logger.error(f"Failed to create research_trending_companies task: {e}")
            raise

    @task
    def pick_best_company(self) -> Task:
        """Create the pick best company task."""
        try:
            return Task(
                config=self.tasks_config['pick_best_company'],
            )
        except Exception as e:
            logger.error(f"Failed to create pick_best_company task: {e}")
            raise

    @crew
    def crew(self) -> Crew:
        """Creates the StockPicker crew with proper error handling."""

        try:
            manager = Agent(
                config=self.agents_config['manager'],
                allow_delegation=True
            )
            
            # Create memory storage with proper error handling
            memory_path = "./memory"
            ltm_db_path = os.path.join(memory_path, "long_term_memory_storage.db")
            
            crew_instance = Crew(
                agents=self.agents,
                tasks=self.tasks, 
                process=Process.hierarchical,
                verbose=True,
                manager_agent=manager,
                memory=True,
                # Long-term memory for persistent storage across sessions
                long_term_memory=LongTermMemory(
                    storage=LTMSQLiteStorage(db_path=ltm_db_path)
                ),
                # Short-term memory for current context using RAG
                short_term_memory=ShortTermMemory(
                    storage=RAGStorage(
                        embedder_config={
                            "provider": "openai",
                            "config": {
                                "model": 'text-embedding-3-small'
                            }
                        },
                        type="short_term",
                        path=memory_path
                    )
                ),
                # Entity memory for tracking key information about entities
                entity_memory=EntityMemory(
                    storage=RAGStorage(
                        embedder_config={
                            "provider": "openai",
                            "config": {
                                "model": 'text-embedding-3-small'
                            }
                        },
                        type="short_term",
                        path=memory_path
                    )
                ),
            )
            
            logger.info("StockPicker crew created successfully")
            return crew_instance
            
        except Exception as e:
            logger.error(f"Failed to create StockPicker crew: {e}")
            raise
