from crewai import Agent
from agents.knowledge_agent import KnowledgeAgent

def create_knowledge_agent():
    return Agent(
        role="Car Knowledge Agent",
        goal="Provide accurate car model information",
        backstory="Expert on dealership inventory",
        verbose=True,
        tools=[],
        allow_delegation=False
    )
