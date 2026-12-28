from crewai import Agent, LLM


def create_writer_agent(topic: str, llm: LLM) -> Agent:
    return Agent(
        role="Content Writer",
        goal=f"Write an informative, engaging, and well-structured article about: {topic}",
        backstory=(
            "You are a skilled writer who turns research-backed outlines into clear, "
            "readable articles using real facts and insights from the Content Planner."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )
