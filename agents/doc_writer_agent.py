from langchain.agents import create_agent

from prompts.doc_writer_agent_prompt import DOC_WRITER_AGENT_PROMPT


def create_doc_writer_agent(llm):
    tools_of_the_agent = []

    doc_writer_agent = create_agent(
        llm,
        tools_of_the_agent,
        system_prompt=DOC_WRITER_AGENT_PROMPT,
    )
    return doc_writer_agentteam_supervisor_node.py