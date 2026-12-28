from crewai import Agent, LLM

from tools import web_search


def create_planner_agent(topic: str, llm: LLM) -> Agent:
    return Agent(
        role="Content Planner",
        goal=f"Research the latest information and plan a clear, engaging outline about: {topic}",
        backstory=(
            "You are an experienced content strategist who uses web search to gather "
            "accurate, up-to-date facts, trends, and key points before designing a "
            "well-structured content plan."
        ),
        tools=[web_search],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )
