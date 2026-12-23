from langchain_core.messages import AnyMessage

def append_messages(old: list[AnyMessage], new: list[AnyMessage]) -> list[AnyMessage]:
    return old + new