from langgraph.graph import START, StateGraph

from agents.doc_writer_agent import create_doc_writer_agent
from agents.read_portfolio_agent import create_read_portfolio_agent
from agents.search_agent import create_search_agent
from nodes.doc_writer_node import create_doc_writer_node
from nodes.read_portfolio_node import create_read_portfolio_node
from nodes.search_node import create_search_node
from nodes.team_supervisor_node import create_team_supervisor_node
from states.portfolio_state import PortfolioState


def build_portfolio_workflow(llm):

    # 1. Create the three agents, all with the same LLM
    read_portfolio_agent = create_read_portfolio_agent(llm)
    search_agent = create_search_agent(llm)
    doc_writer_agent = create_doc_writer_agent(llm)

    # 2. Create the four nodes: the supervisor and one node per agent
    team_supervisor_node = create_team_supervisor_node(llm)
    read_portfolio_node = create_read_portfolio_node(read_portfolio_agent)
    search_node = create_search_node(search_agent)
    doc_writer_node = create_doc_writer_node(doc_writer_agent)

    # 3. Put the nodes in the graph, each with its name
    graph_builder = StateGraph(PortfolioState)
    graph_builder.add_node("team_supervisor", team_supervisor_node)
    graph_builder.add_node("read_portfolio_agent", read_portfolio_node)
    graph_builder.add_node("search_agent", search_node)
    graph_builder.add_node("doc_writer_agent", doc_writer_node)

    # 4. The workflow always starts with the supervisor
    graph_builder.add_edge(START, "team_supervisor")

    # 5. Compile the graph so it can be run
    portfolio_workflow = graph_builder.compile()
    return portfolio_workflow