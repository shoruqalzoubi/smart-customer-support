# Smart Customer Support System

An AI-powered, multi-agent customer support system designed for an electronics store. The system uses a Supervisor-based architecture to understand customer requests, delegate tasks to specialized AI agents, and generate helpful responses through an interactive web interface.

## Live Demo

- **Frontend:** [Smart Customer Support](https://smart-customer-support-frontend.onrender.com)
- **Backend API:** [FastAPI Backend](https://smart-customer-support-vw7c.onrender.com)
- **API Documentation:** [Swagger UI](https://smart-customer-support-vw7c.onrender.com/docs)

> **Note:** This project currently uses demo product data, sample order records, and predefined store policies. It is a portfolio MVP and is not connected to a real store or live order management system. The backend is hosted on Render's free tier, so the first request after inactivity may take longer due to cold starts.

---

## Overview

Traditional customer support systems often require customers to navigate multiple departments to get answers about products, pricing, orders, and store policies.

Smart Customer Support addresses this challenge through a multi-agent AI architecture.

A central **Supervisor Agent** analyzes incoming customer messages and delegates tasks to specialized agents. Each agent focuses on a specific support domain, while the Supervisor coordinates their work and delivers a unified response.

The system provides a conversational interface where customers can ask questions naturally without needing to understand the underlying workflow.

## Key Features

- **Multi-Agent Architecture:** Specialized AI agents collaborate through a central Supervisor.
- **Intelligent Task Routing:** Customer requests are directed to the appropriate specialist.
- **Product Assistance:** Search and retrieve product information.
- **Pricing Assistance:** Perform calculations involving prices, discounts, and taxes.
- **Policy Support:** Answer questions using predefined store policies.
- **Order Lookup:** Retrieve order information from sample order records.
- **Web Research:** Use Tavily to retrieve relevant external information when needed.
- **Conversational Memory:** Maintain conversation context using LangGraph checkpointing.
- **Interactive Chat Interface:** Communicate with the system through a React-based frontend.
- **REST API:** Expose customer support functionality through FastAPI endpoints.

## System Architecture

The application follows a Supervisor-based multi-agent architecture.

```mermaid
flowchart TD
    A[Customer] --> B[React Chat Interface]
    B --> C[FastAPI Backend]
    C --> D[Support Service]
    D --> E[Supervisor Agent]

    E --> F[Product Specialist]
    E --> G[Pricing Specialist]
    E --> H[Research Specialist]

    F --> I[Product Data]
    G --> J[Calculator Tools]
    H --> K[Store Policies]
    H --> L[Order Records]
    H --> M[Tavily Search]

    F --> E
    G --> E
    H --> E

    E --> N[Final Response]
    N --> C
    C --> B
    B --> A
```

### Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Understands customer requests, coordinates specialists, and generates final responses. |
| Product Specialist | Handles product-related questions and retrieves product information. |
| Pricing Specialist | Handles pricing calculations, discounts, and taxes. |
| Research Specialist | Handles store policy questions, sample order lookups, and external web research. |

The Supervisor can also respond directly to general questions that do not require a specialist.

## Technology Stack

### AI & Agent Framework
- Python
- LangChain
- LangGraph
- Groq LLM API
- Tavily Search API

### Backend
- FastAPI
- Pydantic
- Uvicorn

### Frontend
- React
- TypeScript
- Vite
- CSS

### Deployment & Development
- Docker
- Render
- Git
- GitHub

## Project Structure

```text
smart-customer-support/
│
├── agents/
│   ├── tools.py
│   ├── workers.py
│   └── supervisor.py
│
├── api/
│   ├── main.py
│   └── schemas.py
│
├── core/
│   ├── models.py
│   └── rules.py
│
├── data/
│   ├── policies/
│   │   ├── return_policy.md
│   │   ├── shipping_policy.md
│   │   └── warranty_policy.md
│   │
│   └── sample_data/
│       └── order.json
│
├── frontend/
│   └── src/
│       ├── components/
│       ├── services/
│       │   └── chatService.ts
│       ├── types/
│       │   └── chat.ts
│       ├── App.tsx
│       ├── App.css
│       └── main.tsx
│
├── infra/
│   ├── config.py
│   └── llm.py
│
├── services/
│   └── support_service.py
│
├── main.py
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env.example
└── README.md
```

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.12+
- Node.js and npm
- Git
- Docker (optional)

You will also need API keys for:
- Groq
- Tavily

### 1. Clone the Repository

```bash
git clone https://github.com/shoruqalzoubi/smart-customer-support.git

cd smart-customer-support
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
GROQ_TEMPERATURE=0.0

TAVILY_API_KEY=your_tavily_api_key

LANGSMITH_TRACING=false
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=smart-customer-support
LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
```

Replace the placeholder values with your own API keys.

**Security:** Never commit your `.env` file or expose API keys in frontend code or public repositories.

### 3. Run the Backend

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
pip install .
```

Start the FastAPI server:

```bash
uvicorn api.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 4. Run the Frontend

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file inside the `frontend` directory:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the development server:

```bash
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

## API Endpoints

The backend exposes the following REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health status. |
| POST | `/api/chat` | Send a customer message and receive an AI-generated response. |

### Chat Request Example

```json
{
  "message": "What is your return policy?",
  "conversation_id": null
}
```

### Chat Response Example

```json
{
  "answer": "You can request a return within 14 calendar days...",
  "conversation_id": "conversation-id",
  "success": true
}
```

A conversation ID can be reused to maintain conversation context across requests.

## Docker Deployment

The backend can also be built and run using Docker.

Build the image:

```bash
docker build -t smart-customer-support .
```

Run the container:

```bash
docker run --rm -p 8000:8000 --env-file .env smart-customer-support
```

The API will be available at:

```text
http://localhost:8000
```

## Deployment

The application is deployed on Render using two separate services:

| Component | Render Service |
|---|---|
| Backend | Docker Web Service |
| Frontend | Static Site |

The frontend communicates with the backend through HTTP requests using the configured `VITE_API_BASE_URL`.

Cross-origin communication is enabled through FastAPI CORS configuration.

## Current Limitations

This version is an MVP intended to demonstrate the multi-agent architecture and full-stack integration.

Current limitations include:

- Product information relies on demo product data.
- Order lookup uses local sample records rather than a live order management system.
- Store policies are predefined Markdown documents.
- Conversation state uses an in-memory checkpoint saver and is not permanently stored.
- External research depends on Tavily API availability and usage limits.
- LLM responses depend on the configured Groq model and API quotas.

## Future Improvements

Potential future enhancements include:

- Persistent conversation storage using PostgreSQL.
- Integration with real product catalogs and inventory systems.
- Integration with live order tracking APIs.
- Customer authentication and conversation history.
- Human agent escalation for complex support requests.
- Improved error handling, monitoring, and rate-limit management.
- More advanced agent evaluation and response quality testing.

## Author

**Shorooq Alzoubi**

Data Science & Artificial Intelligence Graduate

[GitHub](https://github.com/shoruqalzoubi)

---

*Built to explore multi-agent AI systems, intelligent task delegation, and full-stack AI application development.*
