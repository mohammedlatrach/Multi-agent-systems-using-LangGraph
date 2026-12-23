from typing import Literal

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import END
from langgraph.types import Command
from pydantic import BaseModel, Field

from prompts.supervisor_prompt import SUPERVISOR_PROMPT
from states.portfolio_state import PortfolioState

MAXIMUM_NUMBER_OF_SUPERVISOR_CALLS = 8


class SupervisorDecision(BaseModel):
    next_agent: Literal["read_portfolio_agent", "search_agent", "doc_writer_agent", "FINISH"]
    instruction: str = Field(
        description="The task for the chosen agent. With FINISH: a short reply to the user."
    )


def create_team_supervisor_node(llm):
    supervisor_llm = llm.with_structured_output(SupervisorDecision)

    def team_supervisor_node(state: PortfolioState):
        # 1. Safety: stop if the supervisor has already called agents too many times
        if state.counter >= MAXIMUM_NUMBER_OF_SUPERVISOR_CALLS:
            return Command(goto=END)

        # 2. The supervisor reads the conversation and makes a decision
        messages_for_supervisor = [SystemMessage(SUPERVISOR_PROMPT)] + state.messages
        decision = supervisor_llm.invoke(messages_for_supervisor)

        # 3a. If the decision is FINISH, the workflow ends
        if decision.next_agent == "FINISH":
            if state.counter == 0:
                # No agent worked, so the supervisor answers the user itself
                reply = AIMessage(decision.instruction, name="team_supervisor")
                return Command(goto=END, update={"messages": [reply]})
            return Command(goto=END)

        # 3b. Otherwise, we give a task to the chosen agent
        task = HumanMessage(
            f"Task for {decision.next_agent}: {decision.instruction}",
            name="team_supervisor",
        )
        return Command(
            goto=decision.next_agent,
            update={"messages": [task], "counter": state.counter + 1},
        )

    return team_supervisor_node