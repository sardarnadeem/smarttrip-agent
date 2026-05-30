# SmartTrip Agent: Multi-Agent AI Travel Planner

## Overview

SmartTrip Agent is an Agentic AI travel planning system built with LangGraph, Groq, Streamlit, and multiple external APIs.

The application uses a multi-agent architecture to generate personalized travel plans based on user preferences, budget, destination, travel dates, and interests.

The system combines real-time travel research, weather forecasts, flight information, attractions, accommodation recommendations, transport estimates, budget planning, and persistent memory to create intelligent travel itineraries.

---

## Demo Video

Click below to watch the demo:

[🎥 Watch SmartTrip Agent Demo](https://youtu.be/TaCXRKaFt60)

---

## Screenshots

### Home Page
![Home Page](screenshots/home_page.png)
### Agent Progress
![Agent Progress](screenshots/agent_progress.png)
### Final Travel Plan
![Final Travel Plan](screenshots/final_travel_plan.png)

## Features

* Multi-Agent Architecture using LangGraph
* Groq-powered reasoning and planning
* AviationStack flight and airport information
* Tavily-powered travel research
* OpenWeather forecasts
* OpenTripMap attractions and points of interest
* OSRM transport distance estimation
* Persistent JSON memory
* Budget planning and cost estimation
* Travel checklist generation
* Final AI-generated travel plan
* Downloadable travel plan
* Streamlit web interface

---

## Technology Stack

### AI & Agent Frameworks

* LangGraph
* Groq LLM
* Agentic AI Architecture

### APIs

* Tavily Search API
* AviationStack API
* OpenWeather API
* OpenTripMap API
* OSRM API

### Frontend

* Streamlit

### Backend

* Python

### Memory

* Local JSON Storage

---

## Multi-Agent Workflow

```text
Input Parser Agent
    ↓
Memory Agent
    ↓
Destination Research Agent
    ↓
Flight Agent
    ↓
Weather Agent
    ↓
Attraction Agent
    ↓
Accommodation Agent
    ↓
Food and Event Agent
    ↓
Transport Agent
    ↓
Budget Agent
    ↓
Checklist Agent
    ↓
Review Agent
    ↓
Save Memory Agent
```

## Architecture Diagram

```mermaid
flowchart TD
    A[User Input in Streamlit] --> B[Input Parser Agent]
    B --> C[Memory Agent]
    C --> D[Destination Research Agent]
    D --> E[Flight Agent]
    E --> F[Weather Agent]
    F --> G[Attraction Agent]
    G --> H[Accommodation Agent]
    H --> I[Food and Event Agent]
    I --> J[Transport Agent]
    J --> K[Budget Agent]
    K --> L[Checklist Agent]
    L --> M[Review Agent]
    M --> N[Save Memory Agent]
    N --> O[Final Travel Plan]

    D --> T[Tavily API]
    E --> AS[AviationStack API]
    E --> T
    F --> OW[OpenWeather API]
    G --> OT[OpenTripMap API]
    J --> OS[OSRM API]
    B --> GQ[Groq LLM]
    K --> GQ
    L --> GQ
    M --> GQ
    C --> MEM[Local JSON Memory]
    N --> MEM
```
## Project Structure

```text
smarttrip-agent/
│
├── app.py
├── graph_builder.py
├── state.py
├── groq_utils.py
├── memory_store.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── agents/
│   ├── __init__.py
│   ├── input_parser_agent.py
│   ├── memory_agent.py
│   ├── destination_research_agent.py
│   ├── flight_agent.py
│   ├── weather_agent.py
│   ├── attraction_agent.py
│   ├── accommodation_agent.py
│   ├── food_event_agent.py
│   ├── transport_agent.py
│   ├── budget_agent.py
│   ├── checklist_agent.py
│   ├── review_agent.py
│   └── save_memory_agent.py
│
├── tools/
│   ├── __init__.py
│   ├── tavily_tool.py
│   ├── aviationstack_tool.py
│   ├── openweather_tool.py
│   ├── opentripmap_tool.py
│   └── osrm_tool.py
│
├── memory/
│   └── user_memory.json
│
├── screenshots/
│   ├── home_page.png
│   ├── agent_progress.png
│   └── final_travel_plan.png
│
└── assets/
    └── smarttrip-demo.mp4
```

---

## Installation

```bash
git clone https://github.com/sardarnadeem/smarttrip-agent.git

cd smarttrip-agent

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file and add your API keys.

---

## Run

```bash
streamlit run app.py
```

---

