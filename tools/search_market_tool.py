from langchain_tavily import TavilySearch

MAXIMUM_NUMBER_OF_WEBSITES = 5
SEARCH_TOPIC = "finance"

tavily_tool = TavilySearch(
    max_results=MAXIMUM_NUMBER_OF_WEBSITES,
    topic=SEARCH_TOPIC,
)