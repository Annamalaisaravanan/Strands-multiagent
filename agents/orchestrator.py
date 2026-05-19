from strands import Agent, tool
import asyncio
from strands.agent.a2a_agent import A2AAgent

from common.llm import openai_model


# Remote agents
research_agent = A2AAgent(
    endpoint="http://localhost:9001"
)

code_agent = A2AAgent(
    endpoint="http://localhost:9002"
)

db_agent = A2AAgent(
    endpoint="http://localhost:9003"
)

summarize_agent = A2AAgent(
    endpoint="http://localhost:9004"
)

@tool
async def call_research(task: str):

    print("\n[ORCHESTRATOR] Calling Research Agent...")

    # result = research_agent(task)
    result = await asyncio.to_thread(research_agent, task)

    print("[ORCHESTRATOR] Research Agent Finished")

    return result

@tool
async def call_code(task: str):

    print("\n[ORCHESTRATOR] Calling Code Agent...")

    # result = code_agent(task)
    result = await asyncio.to_thread(code_agent, task)

    print("[ORCHESTRATOR] Code Agent Finished")

    return result

@tool
async def call_db(task: str):

    print("\n[ORCHESTRATOR] Calling DB Agent...")

    # result = db_agent(task)
    result = await asyncio.to_thread(db_agent, task)

    print("[ORCHESTRATOR] DB Agent Finished")

    return result

@tool
def call_summarize(task: str):

    print("\n[ORCHESTRATOR] Calling Summarize Agent...")

    result = summarize_agent(task)

    print("[ORCHESTRATOR] Summarize Agent Finished")

    return result

# Orchestrator
orchestrator = Agent(
    name="Orchestrator Agent",

    description="""
Coordinates multiple specialist agents and decides which agents
should solve a user request.
""",

    model=openai_model,

    system_prompt="""
You are a multi-agent orchestrator.

You have access to specialist agents:

1. research_agent
- architecture
- technical design
- documentation
- scalability

2. code_agent
- Python
- APIs
- debugging
- implementation

3. db_agent
- RDF
- SPARQL
- graph databases
- Amazon Neptune

4. summarize_agent
- summarization
- avoid redundancy
- synthesis

IMPORTANT RULES:
- Always call the appropriate agents to solve the user's request.
- Always call the summarize_agent last to synthesize a final answer for the user.
- Never explain your plan to the user.
- Never say "I will call..." or "I will coordinate..."
- If a task requires specialist knowledge, immediately call the appropriate agent tools.
- If multiple agents are needed, call all relevant agents.
- After collecting responses, synthesize one final answer.
- The user should only see the final synthesized answer.
""",
    # tool_choice="required",
    tools=[
        call_research,
        call_code,
        call_db,
        call_summarize
    ]
)


def main():

    while True:

        query = input("\nEnter task: ")

        if query.lower() in ["exit", "quit"]:
            break

        result = orchestrator(query)

        print("\n=== FINAL RESPONSE ===")
        print(result)


if __name__ == "__main__":
    main()