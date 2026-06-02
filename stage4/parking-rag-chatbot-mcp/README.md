# Smart Parking HITL Chatbot
# Smart Parking HITL Chatbot

An AI-powered Parking Reservation Chatbot built using **Retrieval-Augmented Generation (RAG)** architecture with **LangChain**, **FastAPI**, **Streamlit**, **FAISS**, **Groq LLM**, and **SQLite**.

The system supports:

- Intelligent parking information retrieval
- Interactive parking reservation workflow
- Human-in-the-Loop (HITL) administrator approval
- MCP/File-processing reservation storage
- Security guard rails
- Automated testing
- Evaluation metrics and performance analysis

---

# Project Stages
# Project Stages

## Stage 1 — RAG Chatbot System
## Stage 1 — RAG Chatbot System

Implemented:
- RAG architecture
- FAISS vector database
- Parking information retrieval
- Reservation workflow
- Guard rails
- Evaluation metrics

---

## Stage 2 — Human-in-the-Loop Agent
## Stage 2 — Human-in-the-Loop Agent

Implemented:
- Administrator agent
- Reservation escalation
- Approval / rejection system
- Reservation status tracking
- REST API communication

---

## Stage 3 — MCP/File Processing Server
## Stage 3 — MCP/File Processing Server

Implemented:
- FastAPI-based MCP/file-processing workflow
- Automatic reservation writing after approval
- Secure admin endpoints
- Persistent reservation storage

---

# Features
# Features

## AI Chatbot
## AI Chatbot

The chatbot can answer:

- Parking charges
- Parking location
- Working hours
- Reservation process
- Parking rules

---

## Interactive Reservation Workflow
## Interactive Reservation Workflow

The chatbot collects:

- User name
- Vehicle number
- Reservation date
- Reservation time

Reservations are stored in SQLite database.

---

## Human-in-the-Loop Approval System
## Human-in-the-Loop Approval System

Workflow:

1. User submits reservation
2. Reservation saved as `PENDING`
3. Admin reviews request
4. Admin approves/rejects reservation
5. User checks final reservation status

---

## MCP/File Processing Workflow
## MCP/File Processing Workflow

After approval:

- Reservation details are automatically written into:

```text
storage/approved_reservations.txt
```

Format:

```text
Name | Car Number | Reservation Period | Approval Time
```

Example:

```text
MFK | VEHICLE001 | 01st June 2026 9:00 AM | 2026-06-01 13:15:20
```

---

## Security Features
## Security Features

Implemented protections:

- Unauthorized admin access prevention
- Prompt injection filtering
- Sensitive information filtering
- Secure admin secret verification

---

## Evaluation Metrics
## Evaluation Metrics

Implemented:

- Response latency testing
- Recall@K
- Precision@K

---

## Automated Testing
## Automated Testing

Implemented using:

- pytest

Includes:
- chatbot tests
- reservation tests
- admin agent tests
- guard rails tests
- metrics tests
- MCP/file writer tests

---

# Tech Stack
# Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend | Streamlit |
| LLM | Groq |
| Embedding Model | HuggingFace |
| Vector Database | FAISS |
| RAG Framework | LangChain |
| Database | SQLite |
| Testing Framework | pytest |
| Workflow Support | LangGraph (Architecture Ready) |

---

# System Architecture
# System Architecture

```text
User
   ↓
Streamlit Frontend
   ↓
FastAPI Backend
   ↓
Guard Rails
   ↓
Chatbot Agent (RAG)
   ↓
FAISS Vector Database
   ↓
Groq LLM
   ↓
Response

Reservation Workflow
   ↓
Admin Agent
   ↓
Approve / Reject
   ↓
MCP/File Writer
   ↓
approved_reservations.txt
```

---

# Folder Structure
# Folder Structure

```text
smart-parking-hitl-chatbot/
│
├── app/
│   ├── admin/
│   ├── api/
│   ├── chatbot/
│   ├── database/
│   ├── evaluation/
│   ├── guardrails/
│   ├── mcp/
│   ├── rag/
│   └── reservation/
│
├── data/
│   └── parking_info.txt
│
├── storage/
│   └── approved_reservations.txt
│
├── tests/
│
├── .github/
│   └── workflows/
│
├── faiss_index/
│
├── .env
├── create_index.py
├── Dockerfile
├── frontend.py
├── main.py
├── pytest.ini
├── README.md
└── requirements.txt
```

---

#  Installation

## 1️⃣ Clone Repository

```bash
git clone <your_repository_url>
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Get API key from:

```text
https://console.groq.com/keys
```

---

# Create Vector Database
# Create Vector Database

Run:

```bash
python create_index.py
```

This generates:

```text
faiss_index/
```

---

# Run Backend Server
# Run Backend Server

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API Docs:

```text
http://127.0.0.1:8000/docs
```

---

# Run Frontend
# Run Frontend

Open new terminal:

```bash
streamlit run frontend.py
```

Frontend URL:

```text
http://localhost:8501
```

---

# Example Queries
# Example Queries

## Parking Information

```text
What are parking charges?
```

```text
What are working hours?
```

```text
Where is parking located?
```

---

# Reservation Example
# Reservation Example

```text
I want to reserve parking
```

The chatbot collects:
- Name
- Vehicle number
- Reservation date
- Reservation time

---

# Administrator APIs
# Administrator APIs

## View Pending Reservations

```http
GET /admin/pending
```

---

## Approve Reservation

```http
POST /admin/approve/{reservation_id}
```

---

## Reject Reservation

```http
POST /admin/reject/{reservation_id}
```

---

# Admin Security
# Admin Security

Admin APIs require secret key:

```text
epam123
```

Unauthorized users receive:

```json
{
  "error": "Unauthorized Access"
}
```

---

# Performance Testing
# Performance Testing

Run:

```bash
python -m app.evaluation.performance
```

Example Output:

```text
Query: What are parking charges?
Latency: 12.2 seconds

Query: Where is parking located?
Latency: 7.19 seconds
```

---

# Evaluation Metrics
# Evaluation Metrics

Run:

```bash
python -m app.evaluation.metrics
```

Example Output:

```text
Recall@K: 0.9
Precision@K: 0.75
```

---

# Automated Testing
# Automated Testing

Run all tests:

```bash
pytest
```

Example Output:

```text
================= 12 passed =================
```

---

# Database Schema
# Database Schema

## Reservations Table

| Column | Type |
|---|---|
| id | INTEGER |
| name | TEXT |
| vehicle_number | TEXT |
| reservation_date | TEXT |
| reservation_time | TEXT |
| status | TEXT |

