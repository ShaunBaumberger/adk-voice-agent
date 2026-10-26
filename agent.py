from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    name="voice_agent",
    # A Live model: talks over a persistent two-way connection, so you can speak and interrupt.
    model="gemini-3.8-live",
    description="A voice assistant that can search the web.",
    instruction="""
    You are a friendly voice assistant. Keep answers short and conversational,
    because they are spoken out loud. Use Google Search for anything current.
    Use metric units (°C, km).
    """,
    tools=[google_search],
)
