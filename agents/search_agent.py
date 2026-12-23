from langchain.agents import create_agent

from prompts.search_agent_prompt import SEARCH_AGENT_PROMPT
from tools.search_market_tool import tavily_tool


def create_search_agent(llm):
    tools_of_the_agent = [tavily_tool]

    search_agent = create_agent(
        llm,
        tools_of_the_agent,
        system_prompt=SEARCH_AGENT_PROMPT,
    )
    return search_agent