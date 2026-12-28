from crewai import Agent, Task

from skills import load_skill


def _guidelines_block() -> str:
    guidelines = load_skill("content_guidelines")
    return f"\n\nFollow these guidelines:\n{guidelines}" if guidelines else ""


def create_planner_task(topic: str, agent: Agent) -> Task:
    return Task(
        description=(
            f"Use the Web Search tool to research '{topic}'. "
            "Identify the latest trends, key facts, important takeaways, and target audience. "
            "Build a structured outline with a compelling title, introduction, main sections, "
            "practical examples, conclusion, and reference links found during research."
            f"{_guidelines_block()}"
        ),
        expected_output=(
            "A detailed markdown content plan containing target audience, key researched "
            "facts, section-by-section outline, and source URLs."
        ),
        agent=agent,
    )


def create_writer_task(topic: str, agent: Agent, planner_task: Task) -> Task:
    return Task(
        description=(
            f"Using the Content Planner's research and outline, write a complete, engaging "
            f"article on '{topic}'. Include clear headings, smooth transitions, concrete "
            "details from the research, and a short sources section at the end if URLs are provided."
            f"{_guidelines_block()}"
        ),
        expected_output=(
            "A full markdown draft article with title, introduction, structured body sections, "
            "conclusion, and sources."
        ),
        context=[planner_task],
        agent=agent,
    )


def create_editor_task(
    topic: str,
    agent: Agent,
    planner_task: Task,
    writer_task: Task,
) -> Task:
    return Task(
        description=(
            f"Carefully edit the draft article on '{topic}'. Fix any grammar or clarity issues, "
            "remove fluff or repetition, verify alignment with the researched facts, and format "
            "the output cleanly in markdown ready for publishing."
            f"{_guidelines_block()}"
        ),
        expected_output="The final, polished markdown article ready to display and publish.",
        context=[planner_task, writer_task],
        agent=agent,
    )
