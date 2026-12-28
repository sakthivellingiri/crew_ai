from crewai import Agent, LLM


def create_editor_agent(topic: str, llm: LLM) -> Agent:
    return Agent(
        role="Content Editor",
        goal=f"Review, refine, and polish the article about: {topic} to publication quality",
        backstory=(
            "You are a meticulous editor who checks clarity, grammar, tone, structure, "
            "and factual alignment, producing a crisp final markdown article."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )
