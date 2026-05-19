from strands import Agent
from strands.multiagent.a2a import A2AServer

from common.llm import openai_model


db_agent = Agent(
    name="DB Agent",
    description="Expert in databases, SQL, graph databases, Neptune, and schema design.",
    model=openai_model,
    system_prompt="""
You are an expert database architect and engineer.

Responsibilities:
- database design
- SQL optimization
- graph database management
- Neptune integration
- schema design
"""
)

if __name__ == "__main__":
    
    server = A2AServer(
        agent=db_agent,
        host="0.0.0.0",
        port=9003
    )

    server.serve()