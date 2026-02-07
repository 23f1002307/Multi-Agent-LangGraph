from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import StateGraph, END

from state import AgentState
from orchestrator import orchestrator
from agents.calculator_agent import calculator_agent
from agents.search_agent import search_agent
from agents.rag_agent import rag_agent

# -------------------------------
# BUILD GRAPH
# -------------------------------

graph = StateGraph(AgentState)

graph.add_node("orchestrator", orchestrator)
graph.add_node("calculator", calculator_agent)
graph.add_node("search", search_agent)
graph.add_node("rag", rag_agent)

graph.set_entry_point("orchestrator")

graph.add_conditional_edges(
    "orchestrator",
    lambda state: state["decision"],
    {
        "calculator": "calculator",
        "search": "search",
        "rag": "rag"
    }
)

graph.add_edge("calculator", END)
graph.add_edge("search", END)
graph.add_edge("rag", END)

app = graph.compile()

# -------------------------------
# TERMINAL LOOP
# -------------------------------

if __name__ == "__main__":
    print("\nMulti-Agent System (Phase-3 Demo)")
    print("Type 'exit' to quit\n")

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            break

        state = {
            "query": query,
            "decision": "",
            "result": ""
        }

        output = app.invoke(state)

        print(f"\nAgent used: {output['decision']}")
        print(f"Answer:\n{output['result']}")
        print("-" * 60)
