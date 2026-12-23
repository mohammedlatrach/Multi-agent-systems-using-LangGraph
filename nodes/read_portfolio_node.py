from langchain_core.messages import HumanMessage
from langgraph.types import Command

from states.portfolio_state import PortfolioState


def create_read_portfolio_node(read_portfolio_agent):

    def read_portfolio_node(state: PortfolioState):
        # 1. The agent reads the whole conversation and does its job
        agent_result = read_portfolio_agent.invoke({"messages": state.messages})

        # 2. We keep only its last message: its final answer
        agent_answer_text = agent_result["messages"][-1].text
        agent_answer = HumanMessage(agent_answer_text, name="read_portfolio_agent")

        # 3. We add the answer to the state and give control back to the supervisor
        return Command(goto="team_supervisor", update={"messages": [agent_answer]})

    return read_portfolio_node