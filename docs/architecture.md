# Voxaria System Architecture

## System Overview

Voxaria: The Lost Voice Chronicles is a multi-tier, multi-agent web application built to deliver adaptive, accessibility-first rehabilitation quests powered by Microsoft Foundry IQ persistent memory.

The system is designed around five primary layers:
1. **Frontend** — user-facing experience
2. **Backend API** — request routing, session, and authentication
3. **Agent Orchestrator** — multi-agent coordination
4. **Memory Layer** — Microsoft Foundry IQ integration
5. **Data Store** — progress, logs, and persistent records

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────┐
│                      FRONTEND                           │
│              React / Next.js + Tailwind                 │
│                                                         │
│  ┌──────────┐  ┌────────────┐  ┌──────────────────┐   │
│  │  Quest   │  │  Chat UI   │  │  Progress        │   │
│  │  Screen  │  │  + Voice   │  │  Dashboard       │   │
│  └──────────┘  └────────────┘  └──────────────────┘   │
└───────────────────────┬─────────────────────────────────┘
                        │ HTTPS / WebSocket
┌───────────────────────▼─────────────────────────────────┐
│                    BACKEND API                           │
│              FastAPI (Python 3.10+)                      │
│                                                         │
│  Auth  │  Session Mgmt  │  Rate Limit  │  Quest Router  │
└───────────────────────┬─────────────────────────────────┘
                        │ Internal RPC
┌───────────────────────▼─────────────────────────────────┐
│               AGENT ORCHESTRATOR                        │
│         Classifies intent, routes to agents             │
│                                                         │
│  ┌────────────┐  ┌────────────┐  ┌────────────────┐   │
│  │  Quest     │  │  Coach     │  │  Accessibility  │   │
│  │  Agent     │  │  Agent     │  │  Agent          │   │
│  └────────────┘  └────────────┘  └────────────────┘   │
│                  ┌────────────┐                         │
│                  │  Memory    │                         │
│                  │  Agent     │                         │
│                  └─────┬──────┘                         │
└───────────────────────┬┴────────────────────────────────┘
                        │ API Calls
┌───────────────────────▼─────────────────────────────────┐
│          MICROSOFT FOUNDRY IQ MEMORY LAYER              │
│                                                         │
│   User Profile  │  Session History  │  Preferences      │
│   Progress Arc  │  Narrative State  │  Emotional Context│
└───────────────────────┬─────────────────────────────────┘
                        │
┌───────────────────────▼─────────────────────────────────┐
│               DATABASE & LOGS                           │
│         PostgreSQL + Redis + Object Storage             │
│                                                         │
│   Progress Records  │  Session Logs  │  Achievement DB  │
└─────────────────────────────────────────────────────────┘
```

---

## Frontend Responsibilities

| Responsibility | Detail |
|---------------|--------|
| **Quest Rendering** | Display narrative quests with dynamic text and illustrated panels |
| **Chat Interface** | Real-time agent conversation with role-labeled messages |
| **Voice Input** | Web Speech API integration for hands-free interaction |
| **Progress Dashboard** | XP visualization, milestone markers, quest history |
| **Accessibility Panel** | Contrast toggle, font size, screen reader hints |
| **Memory Context Display** | Show users what the system remembers about them |

**Technology Stack:**
- Next.js 14 (App Router)
- Tailwind CSS
- Framer Motion (animations)
- Web Speech API (voice)
- Zustand (state management)
- SWR (data fetching)

---

## Backend Responsibilities

| Responsibility | Detail |
|---------------|--------|
| **Authentication** | JWT-based login, session tokens, refresh handling |
| **Session Management** | Per-session context, quest state, agent conversation history |
| **Request Routing** | Routes frontend requests to the appropriate agent or data service |
| **Rate Limiting** | Prevents abuse and manages API quota for Foundry IQ and LLM calls |
| **Webhook Handling** | Receives agent responses and forwards to frontend via WebSocket |

**Technology Stack:**
- FastAPI (Python 3.10+)
- PostgreSQL (primary data store)
- Redis (session cache, rate limiting)
- Celery (background task queue for memory writes)
- Docker (containerization)

---

## Agent Orchestrator Logic

The orchestrator is the brain of the multi-agent system:

1. **Intent Classification** — Reads the user's message and classifies it as: quest interaction, emotional support request, accessibility adjustment, or memory query
2. **Agent Dispatch** — Routes the classified intent to the correct agent(s)
3. **Parallel Execution** — Where safe, agents respond in parallel (e.g., Coach + Quest simultaneously)
4. **Response Aggregation** — Merges agent outputs into a single coherent user-facing response
5. **Memory Sync** — After each interaction, signals the Memory Agent to flush new context to Foundry IQ

---

## Memory Layer

The memory layer is powered by **Microsoft Foundry IQ**:

- **Read** — At session start, Memory Agent fetches full user profile from Foundry IQ
- **Write** — After each quest interaction, key events are asynchronously written back
- **TTL Management** — Short-term session memory uses Redis; long-term memory persists in Foundry IQ
- **Schema** — Stored as structured JSON with versioning to support forward-compatible updates

> See full memory documentation: [docs/iq-memory.md](iq-memory.md)

---

## Data Flow

```
User Input
    → Frontend captures input (text or voice)
    → Sent to Backend API via HTTP POST / WebSocket
    → Backend authenticates and creates request context
    → Orchestrator classifies intent
    → Agent(s) invoked with context + memory
    → Agent generates response
    → Memory Agent logs session event
    → Response returned to Frontend
    → UI updates in real-time
```

---

## Failure Handling

| Failure Mode | Handling Strategy |
|-------------|------------------|
| **Agent timeout** | Fallback response generated by orchestrator; user notified gracefully |
| **Foundry IQ unavailable** | System falls back to Redis-cached last-known session state |
| **LLM rate limit** | Queue request with user notification; retry with exponential backoff |
| **Frontend disconnect** | WebSocket auto-reconnect with session state recovery |
| **Database failure** | Redis provides short-term buffer; Celery retries failed writes |

---

## Security Notes

- All API endpoints require valid JWT tokens
- Foundry IQ credentials stored exclusively in server environment variables — never exposed to frontend
- All user data encrypted at rest (AES-256) and in transit (TLS 1.3)
- Rate limiting applied at both API gateway and agent orchestrator levels
- User data deletion supported via GDPR-compliant soft-delete pipeline

---

## Scalability Notes

- Agent orchestrator designed as stateless microservice — horizontally scalable
- Foundry IQ memory decouples user state from server instances
- Redis enables session sharing across multiple backend replicas
- Frontend deployable on Vercel CDN for global low-latency delivery
- Background memory writes via Celery prevent blocking the main request path
