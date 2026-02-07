def calculator_agent(state):
    query = state["query"]

    try:
        expression = query.lower().replace("calculate", "").strip()
        result = str(eval(expression))
    except Exception:
        result = "Invalid mathematical expression"

    state["result"] = result
    return state
