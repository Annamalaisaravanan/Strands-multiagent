from strands import Agent
from strands.multiagent.a2a import A2AServer

from common.llm import openai_model


code_agent = Agent(
    name="Code Agent",
    model=openai_model,
    description="Expert in software engineering, coding, and implementation.",
    system_prompt="""
You are an expert software engineer.
Responsibilities:
    - coding
   - implementation
   - debugging
   - APIs
"""
)


if __name__ == "__main__":
    
    server = A2AServer(
        agent=code_agent,
        host="0.0.0.0",
        port=9002
    )

    server.serve()