
from swarm import Agent

research_agent = Agent(
    name="Research Agent",
    instructions="""
    You are a research expert.
    Explain the given topic in detail.
    Include:
    - Definition
    - History
    - Importance
    """
)

analysis_agent = Agent(
    name="Analysis Agent",
    instructions="""
    Analyze the topic.
    Include:
    - Advantages
    - Disadvantages
    - Applications
    """
)

summary_agent = Agent(
    name="Summary Agent",
    instructions="""
    Summarize the topic in 5-6 concise points.
    Also mention the future scope.
    """
)