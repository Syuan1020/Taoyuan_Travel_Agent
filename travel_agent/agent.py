from google.adk.agents import Agent

from .prompts import SYSTEM_PROMPT
from .tools.agent_tools import AGENT_TOOLS


def create_agent(model):
    return Agent(
        name="taoyuan_travel_agent",
        model=model,
        description="桃園智慧旅遊推薦助手",
        instruction=SYSTEM_PROMPT,
        tools=AGENT_TOOLS,
    )
