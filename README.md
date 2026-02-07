\# Multi-Agent AI System using LangGraph



This project demonstrates a terminal-based multi-agent AI system built using LangGraph and LangChain. The system intelligently routes user queries to specialized agents such as a Calculator Agent, Web Search Agent, and a RAG (Retrieval-Augmented Generation) Agent.



The purpose of this project is to showcase how multiple AI agents can collaborate using shared state and explicit workflows without building a web-based interface.



Key Features

\- Multi-agent architecture implemented using LangGraph

\- Orchestrator agent for intelligent query routing

\- Calculator agent for handling mathematical queries

\- Web search agent using DuckDuckGo

\- RAG agent for document-based question answering

\- Terminal-based execution

\- Secure handling of secrets using environment variables



Project Structure

multi\_agent\_phase3/

├── agent\_app.py

├── orchestrator.py

├── state.py

├── agents/

│   ├── calculator\_agent.py

│   ├── search\_agent.py

│   └── rag\_agent.py

├── rag/

│   └── vector\_store.py

├── requirements.txt

├── .gitignore

└── .env



How the System Works

The user enters a query in the terminal. The orchestrator agent analyzes the query and determines its intent. Based on the intent, the query is routed to one of the specialized agents: calculator, web search, or RAG. The selected agent processes the query and returns the result, which is then displayed in the terminal. This design ensures modularity, scalability, and clear separation of responsibilities between agents.



Installation and Setup

Clone the repository using:

git clone https://github.com/USERNAME/multi-agent-langgraph-phase3.git

cd multi-agent-langgraph-phase3



Create a virtual environment:

python -m venv venv

venv\\Scripts\\activate



Install dependencies:

pip install -r requirements.txt



Create a .env file in the project root and add:

OPENAI\_API\_KEY=your\_openai\_api\_key\_here



Running the Application

Start the application using:

python agent\_app.py



You will see a prompt indicating that the multi-agent system is running. Type your queries directly in the terminal. Type exit to stop the application.



Example Queries

calculate 15 \* 6

search who is Alan Turing

What is the fundamental use of LangGraph?



Technologies Used

Python, LangGraph, LangChain, OpenAI API, FAISS, DuckDuckGo Search



Security

Sensitive data such as API keys are stored in the .env file, which is excluded from version control using .gitignore. No secrets are committed to the repository.



Learning Outcomes

This project helps in understanding multi-agent system design, LangGraph-based workflow orchestration, Retrieval-Augmented Generation, secure configuration management, and modular AI application architecture.



Future Enhancements

Possible improvements include LLM-based orchestration, PDF document ingestion for RAG, conversation memory, and graph visualization.





