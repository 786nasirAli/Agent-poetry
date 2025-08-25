from agents import Agent, Runner, handoff, handoff_span , trace
import asyncio
from connection import config
from dotenv import load_dotenv

poet_agent = Agent(
    name="Poetry Writer Agent",
    instructions="""
    You are the Poet Agent. Your job is to either create a short poem (2 stanzas) in a given style, 
    or accept a user's poem as input and pass it to analyst agents
    """
)


lyrics_poetry_agent = Agent(
    name="lyrics poetry",
    instructions="""You are the Poet Agent specializing in Lyric Poetry.
     Your task is to create short poems (about 2 stanzas) that express personal feelings, emotions,
      or reflections
    """

)

narrative_analyst_agent = Agent(
    name="Narrative Analyst",
    instructions="""
    You are the Narrative Analyst Agent. 
    Your task is to analyze a given poem and decide whether it belongs to Narrative Poetry"""
)

dramatic_analyst_agent = Agent(
    name="Dramatic Analyst",
    instructions="""
    You are the Dramatic Analyst Agent. 
    Your task is to analyze a given poem and decide whether it belongs to Dramatic Poetry"""
)

parent_triage_orchestrator_agent = Agent(
    name="Parent / Triage / Orchestrator Agent",
    instructions="""
    You are the Parent / Orchestrator Agent. Your task is to take a poem (or the output from the Poet Agent), 
    send it to the three Analyst Agents (Lyric, Narrative, Dramatic), collect their evaluations,
     and then decide the poems dominant category""",
    handoffs=[poet_agent, 
    lyrics_poetry_agent, 
    narrative_analyst_agent,
    dramatic_analyst_agent ] 
)

async def main():
    with trace ("poetry-agent"):
        result = await Runner.run(
            parent_triage_orchestrator_agent,
            """Write a 2-stanza poem about a lonely knight traveling through the forest at night. 
The poem should mix deep emotions of sadness with a sense of dramatic performance, 
as if the knight is speaking to the stars. 
After writing the poem, analyze whether it is Lyric, Narrative, or Dramatic poetry.
  """,
            run_config=config
        )
        print(result.final_output)
        print("last agent",result.last_agent.name)
if __name__ == "__main__":
    asyncio.run(main())        

