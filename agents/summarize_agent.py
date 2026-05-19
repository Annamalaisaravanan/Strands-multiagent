from strands import Agent
from strands.multiagent.a2a import A2AServer

from common.llm import openai_model

summarize_agent = Agent(
    name="Summarize Agent",
    model=openai_model,
    description="Expert in summarization and synthesis of information from once the other agents have completed their tasks.",
    system_prompt="""
You are an expert summarization and synthesis agent.
"""
)

if __name__ == "__main__":

    server = A2AServer(
        agent=summarize_agent,
        host="0.0.0.0",
        port=9004
    )

    server.serve()