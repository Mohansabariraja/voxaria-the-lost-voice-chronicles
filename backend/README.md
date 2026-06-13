# Backend — Voxaria

This directory contains the FastAPI backend server for Voxaria: The Lost Voice Chronicles.

## Tech Stack

- **Framework:** FastAPI (Python 3.10+)
- **Database:** PostgreSQL 14+
- **Cache / Sessions:** Redis 7+
- **Task Queue:** Celery (async memory writes)
- **Auth:** JWT (python-jose)
- **Containerization:** Docker

## Structure

```
backend/
├── main.py                   ← FastAPI app entry point
├── requirements.txt          ← Python dependencies
├── Dockerfile
├── routers/
│   ├── auth.py               ← Authentication routes
│   ├── quests.py             ← Quest management routes
│   ├── agents.py             ← Agent dispatch routes
│   ├── memory.py             ← Memory read/write routes
│   └── progress.py           ← Progress and achievement routes
├── services/
│   ├── foundry_iq.py         ← Microsoft Foundry IQ API client
│   ├── agent_orchestrator.py ← Multi-agent orchestration logic
│   └── session.py            ← Session lifecycle management
├── models/
│   ├── user.py               ← User data models
│   ├── quest.py              ← Quest state models
│   └── memory.py             ← Memory schema models
├── middleware/
│   ├── auth.py               ← JWT authentication middleware
│   └── rate_limit.py         ← Rate limiting middleware
└── tests/
    ├── test_quests.py
    ├── test_agents.py
    └── test_memory.py
```

## Getting Started

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
# Runs on http://localhost:8000
# API docs at http://localhost:8000/docs
```

## Environment Variables

```env
DATABASE_URL=postgresql://user:password@localhost:5432/voxaria
REDIS_URL=redis://localhost:6379
FOUNDRY_IQ_API_KEY=your_key_here
SECRET_KEY=your_jwt_secret
OPENAI_API_KEY=your_openai_key
```
