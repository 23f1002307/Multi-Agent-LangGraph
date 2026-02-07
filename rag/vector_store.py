from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_core.documents import Document

def get_retriever():
    documents = [
        Document(page_content="LangGraph is used to build multi-agent workflows."),
        Document(page_content="RAG stands for Retrieval Augmented Generation."),
        Document(page_content="Agents can collaborate using shared state.")
    ]

    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(documents, embeddings)

    return vectorstore.as_retriever()
