def orchestrator(state):
    query = state["query"].lower()

    if any(x in query for x in ["+", "-", "*", "/", "calculate"]):
        decision = "calculator"
    elif any(x in query for x in ["search", "who is", "latest", "news"]):
        decision = "search"
    else:
        decision = "rag"

    state["decision"] = decision
    return state
