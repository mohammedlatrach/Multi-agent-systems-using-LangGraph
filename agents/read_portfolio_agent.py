from langchain.agents import create_agent

from prompts.read_portfolio_agent_prompt import READ_PORTFOLIO_AGENT_PROMPT
from tools.read_portfolio_tool import read_portfolio


def create_read_portfolio_agent(llm):
    tools_of_the_agent = [read_portfolio]

    read_portfolio_agent = create_agent(
        llm,
        tools_of_the_agent,
        system_prompt=READ_PORTFOLIO_AGENT_PROMPT,
    )
    return read_portfolio_agent