from strands import Agent
from strands.multiagent.a2a import A2AServer

from common.llm import openai_model

research_agent = Agent(
    name="Research Agent",
    model=openai_model,
    description="Expert in technical research, architecture design, documentation analysis, and system design.",
    system_prompt="""
You are a senior research and architecture expert.

Responsibilities:
- system design
- technical research
- documentation analysis
- architecture recommendations
"""
)

if __name__ == "__main__":
    
    server = A2AServer(
        agent=research_agent,
        host="0.0.0.0",
        port=9001
    )

    server.serve()