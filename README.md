# LogiMind AI

LogiMind AI is an Agentic AI logistics assistant built using Python, LangChain, LangGraph, and Groq.

## Features

- LLM-powered Supervisor
- Intent classification
- Agent-based routing
- Shipment tracking
- Shipment exception investigation
- Customer communication
- Fallback handling
- Tool-based data retrieval
- LangGraph workflow orchestration

## Architecture

User
    |
    v
Supervisor
    |
    +--> Shipment Agent
    |       |
    |       v
    |   Tracking Tool
    |
    +--> Exception Agent
    |       |
    |       v
    |   Exception Tool
    |
    +--> Customer Agent
    |
    +--> Fallback Agent

## Technologies

- Python
- LangChain
- LangGraph
- Groq
- Pydantic

## Project Structure

```text
app/
├── agents/
│   ├── shipment_agent.py
│   ├── exception_agent.py
│   ├── customer_agent.py
│   └── fallback_agent.py
│
├── data/
│   └── shipment_data.py
│
├── tools/
│   ├── tracking_tool.py
│   └── exception_tool.py
│
├── graph.py
├── langgraph_workflow.py
├── llm.py
├── main.py
├── state.py
└── supervisor.py