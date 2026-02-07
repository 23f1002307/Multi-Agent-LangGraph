from langchain_openai import ChatOpenAI
from rag.vector_store import get_retriever

llm = ChatOpenAI(temperature=0)
retriever = get_retriever()

def rag_agent(state):
    query = state["query"]

    # ✅ FIX: use invoke() instead of get_relevant_documents()
    docs = retriever.invoke(query)

    context = "\n".join(doc.page_content for doc in docs)

    prompt = f"""
    Use the context below to answer the question.

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt).content
    state["result"] = response
    return state
