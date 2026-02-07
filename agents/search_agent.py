from langchain_community.tools import DuckDuckGoSearchRun

search_tool = DuckDuckGoSearchRun()

def search_agent(state):
    query = state["query"]
    result = search_tool.run(query)

    state["result"] = result
    return state
