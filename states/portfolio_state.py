from dataclasses import dataclass
from typing import Annotated
from langchain_core.messages import AnyMessage
from reducers.messages_reducer import append_messages

@dataclass
class PortfolioState:
    messages: Annotated[list[AnyMessage], append_messages]
    counter: int = 0