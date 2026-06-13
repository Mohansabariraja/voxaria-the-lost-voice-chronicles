<div align="center">

# 🌟 Voxaria: The Lost Voice Chronicles

### *Every Quest Reclaims a Voice.*

**Every quest restores more than progress — it restores voice, confidence, and continuity.**

> An **accessibility-first, multi-agent fantasy rehabilitation game** powered by Microsoft Foundry IQ memory and adaptive AI storytelling.

[![License: MIT](https://img.shields.io/badge/License-MIT-gold.svg)](LICENSE)
[![Microsoft IQ](https://img.shields.io/badge/Microsoft-Foundry%20IQ-0078D4?logo=microsoft)](docs/iq-memory.md)
[![GitHub Copilot](https://img.shields.io/badge/Built%20with-GitHub%20Copilot-6e40c9?logo=github)](prompts/copilot-prompts.md)
[![Accessibility](https://img.shields.io/badge/Design-Accessibility%20First-2ecc71)](docs/accessibility.md)
[![Multi-Agent](https://img.shields.io/badge/AI-Multi--Agent%20System-ff6b35)](docs/agent-design.md)
[![Frontend](https://img.shields.io/badge/Frontend-Working%20Demo-blueviolet)](frontend/index.html)
[![Backend](https://img.shields.io/badge/Backend-FastAPI-009688?logo=fastapi)](backend/main.py)

---

> 🏆 **If a judge reviews fifty projects, Voxaria should be the one they still remember an hour later.**

---

### 🎬 Demo Video

> 📽️ **[▶ Watch the Full Demo](demo-video/demo-link.txt)** — See Voxaria in action: quest selection, agent dialogue, memory recall, and accessibility-first design.

---

### 📸 Screenshots

| Home Screen | Quest Selection | Agent Chat |
|:-----------:|:---------------:|:----------:|
| ![Home](screenshots/01-home.png) | ![Quests](screenshots/02-quest-select.png) | ![Agent](screenshots/03-agent-chat.png) |

| Memory & Progress | Accessibility Panel | Victory Screen |
|:-----------------:|:-------------------:|:--------------:|
| ![Memory](screenshots/04-memory-progress.png) | ![A11y](screenshots/05-accessibility.png) | ![Victory](screenshots/06-final-victory.png) |

</div>

---

## 🔥 The Problem

Rehabilitation is hard. The tools that support it are often harder.

- **Motivation collapses fast.** Repetitive exercises feel mechanical and meaningless.
- **Progress is invisible.** Users don't see how far they've come, only how far they have left to go.
- **AI coaches feel cold.** Most tools are functional but emotionally flat — they don't remember you, your story, or your journey.
- **Accessibility is an afterthought.** Voice-friendly interfaces, screen-reader support, and low-cognitive-load UX are rarely built in from day one.
- **There is no narrative.** Recovery without story is endurance without purpose. Users disengage because nothing feels meaningful.

---

## ✨ The Solution — Voxaria

**Voxaria: The Lost Voice Chronicles** transforms recovery into a living fantasy epic.

- 🗺️ **A fantasy adventure world** where each quest maps directly to real rehabilitation progress
- 🤖 **Multi-agent AI system** with specialized agents for questing, coaching, accessibility, and memory
- 🧠 **Microsoft Foundry IQ memory** that stores user preferences, emotional state, session history, and progress context
- 📖 **Adaptive storytelling** that adjusts difficulty, tone, pacing, and narrative based on user state
- ♿ **Accessibility-first design** — voice input, screen reader support, high contrast, keyboard-first navigation — built in from the first line of code

---

## 🎮 Features

| Feature | Description |
|---------|-------------|
| 🤖 **Multi-Agent AI** | Quest, Coach, Accessibility, and Memory agents collaborate in real-time |
| 🗺️ **Adaptive Quests** | Story quests that adjust based on user ability, mood, and session history |
| 🧠 **Foundry IQ Memory** | Microsoft IQ-powered persistent memory for true session continuity |
| 📊 **Progress Tracking** | Visual milestones, XP system, and accuracy trend charts |
| ♿ **Accessibility First** | Voice input, screen reader, keyboard navigation, high contrast — all built-in |
| 🌍 **Fantasy Story World** | Rich narrative world with 6 quests and evolving story arcs |
| 🎯 **Personalized Guidance** | AI coaching that adapts tone, pace, and complexity to each user |
| 🎤 **Voice-Friendly Interaction** | Web Speech API integrated — hands-free quest navigation |
| 🔄 **Session Continuity** | Memory ensures users never lose their place |
| 🏆 **Judge-Friendly Demo Flow** | 2-minute demo path showing the full experience clearly |

---

## ⚙️ How It Works

```
Step 1 → User enters the Voxaria world
         System retrieves memory context from Foundry IQ.
         Interface personalizes itself immediately.

Step 2 → A quest is chosen or AI-assigned
         Quest Agent selects the right narrative challenge
         based on current ability, previous sessions, and emotional context.

Step 3 → AI agents respond in real-time
         Quest Agent drives the narrative.
         Coach Agent provides motivation and corrective guidance.
         Accessibility Agent ensures inclusive interaction.
         Memory Agent records everything that matters.

Step 4 → Memory stores the session
         Foundry IQ captures preferences, achievements, emotional tone,
         and progress markers — ready for the next session.

Step 5 → The world adapts over time
         Future quests become more challenging, more personal, more relevant.

Step 6 → The user sees visible progress
         XP gained. Quests completed. Story advanced. Recovery made real.
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────┐
│         Frontend UI             │
│  (Vanilla HTML/CSS/JS)          │
│  Voice Input | Quest Screen     │
│  Progress Dashboard | Chat UI   │
└──────────────┬──────────────────┘
               │ REST / WebSocket
┌──────────────▼──────────────────┐
│       API Layer / Backend       │
│    (FastAPI — Python 3.10+)     │
│  Auth | Session | Quest Routes  │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│      Agent Orchestrator         │
│   Intent classification +       │
│   parallel agent dispatch       │
├───────────┬───────────┬─────────┤
│           │           │         │
▼           ▼           ▼         ▼
[Quest   [Coach    [Access-  [Memory
 Agent]   Agent]   ibility    Agent]
                   Agent]        │
                                  │
┌────────────────────────────────►▼
│    Microsoft Foundry IQ Memory   │
│  Persistent Context + Profile    │
└──────────────┬───────────────────┘
               │
┌──────────────▼──────────────────┐
│   Database / Logs / Progress    │
│   Store (PostgreSQL + Redis)    │
└─────────────────────────────────┘
```

> 📐 Full architecture details: [`docs/architecture.md`](docs/architecture.md)

---

## 🧠 Microsoft Foundry IQ Integration

> **This section is the heart of what makes Voxaria different.**

Most AI experiences start fresh every session. **Voxaria doesn't.**

### What Voxaria Remembers

| Memory Type | Example |
|-------------|---------|
| **Session History** | "You completed 3 quests last Tuesday. Your accuracy improved by 12%." |
| **User Preferences** | "High contrast mode preferred. Voice input enabled. Slow narrative pace." |
| **Emotional Context** | "Last session ended with frustration. Start this session gently." |
| **Progress Milestones** | "You are Level 4 — The Voice Seeker. You have reclaimed 47 words." |
| **Agent Decisions** | "Quest Agent chose easier quests after two difficult sessions." |
| **Narrative State** | "The Crystal Caves are unlocked. The Shadow Merchant remembers you." |

### Why Judges Should Care

Foundry IQ memory is not a feature bolted on at the end. It is the **architectural spine of Voxaria**. Every agent reads from and writes to the memory layer. This makes Voxaria a genuinely memory-driven AI experience — not a conversational chatbot with a scroll-back log.

> 📖 Full integration documentation: [`docs/iq-memory.md`](docs/iq-memory.md)

---

## 🤖 GitHub Copilot Usage

GitHub Copilot was a core development accelerator throughout Voxaria's build:

- **Agent architecture generation** — Scaffolded multi-agent orchestration patterns and agent base classes
- **Backend API development** — FastAPI route generation, session management, WebSocket streaming
- **UI implementation** — All 6 screens, chat interface, accessibility controls, voice input
- **Documentation** — Architecture diagrams, agent design, accessibility guidelines
- **Debugging workflows** — Async handling issues, memory race conditions, agent response ordering
- **Refactoring support** — Agent concern separation, prompt template optimization
- **Prompt improvement** — Iterating on agent personas and narrative quality

> 📁 See all internal Copilot prompts: [`prompts/copilot-prompts.md`](prompts/copilot-prompts.md)

---

## 🎬 Demo

### 2-Minute Judge Experience

| Time | What Happens |
|------|-------------|
| `0:00 – 0:20` | Home screen loads — Foundry IQ memory visible immediately (name, level, last quest) |
| `0:20 – 0:45` | Quest selection — AI-recommended quest with memory-aware reasoning |
| `0:45 – 1:15` | Agent chat — Quest, Coach, and Memory agents respond with visible role indicators |
| `1:15 – 1:40` | Progress dashboard — XP, accuracy trend chart, milestones, IQ memory panel |
| `1:40 – 2:00` | Victory screen — narrative completion, coach recall from past sessions, memory saved |

> 📋 Full demo plan: [`docs/demo-flow.md`](docs/demo-flow.md)

---

## 🏆 Why Voxaria Stands Out

| Dimension | What Voxaria Does |
|-----------|------------------|
| 🌍 **World-Building** | Every interaction has narrative consequence — the world changes as the user progresses |
| 🤖 **Multi-Agent Intelligence** | Four specialized agents collaborate in real-time with distinct roles |
| ♿ **Accessibility Impact** | Voice, contrast, cognitive load, keyboard — core, not add-ons |
| 🧠 **Memory-Driven Continuity** | Foundry IQ makes every session feel like the next chapter of a personal story |
| ❤️ **Emotional Engagement** | Users invest in their character, quests, and recovery simultaneously |
| 📸 **Demo Value** | Visually compelling — tells its own story in under two minutes |

---

## 📁 Folder Structure

```
Voxaria/
├── README.md                         ← You are here
├── LICENSE                           ← MIT License
├── .gitignore
├── docs/
│   ├── architecture.md               ← Full system architecture
│   ├── agent-design.md               ← Agent roles and collaboration
│   ├── accessibility.md              ← Inclusive design documentation
│   ├── iq-memory.md                  ← Microsoft Foundry IQ integration
│   └── demo-flow.md                  ← 2-minute judge demo plan
├── screenshots/                      ← 6 demo screenshots
├── demo-video/
│   └── demo-link.txt                 ← Video demo link
├── frontend/
│   ├── index.html                    ← ✅ COMPLETE WORKING UI (all 6 screens)
│   └── README.md
├── backend/
│   ├── main.py                       ← ✅ COMPLETE FastAPI backend (all routes)
│   ├── requirements.txt
│   └── README.md
├── agents/
│   ├── __init__.py
│   ├── base_agent.py                 ← ✅ Abstract agent base class
│   ├── quest_agent.py                ← ✅ Quest Agent (narrative + challenges)
│   ├── coach_agent.py                ← ✅ Coach Agent (motivation + emotion)
│   ├── accessibility_agent.py        ← ✅ Accessibility Agent (inclusion)
│   ├── memory_agent.py               ← ✅ Memory Agent (Foundry IQ R/W)
│   ├── orchestrator.py               ← ✅ Agent Orchestrator (dispatch + merge)
│   ├── requirements.txt
│   └── README.md
├── assets/
│   └── README.md
└── prompts/
    └── copilot-prompts.md            ← GitHub Copilot dev prompts
```

---

## 🚀 Quick Start

### ⚡ Option 1 — Windows One-Click (Fastest)

Double-click `start.bat` or run:

```bat
start.bat
```

Choose what to launch:
- `[1]` Frontend only — opens in your browser instantly, zero setup
- `[2]` Backend API — auto-installs Python deps, starts FastAPI
- `[3]` Full Stack — frontend + backend together
- `[4]` Run Agent Tests — runs the full pytest suite

---

### 🌐 Option 2 — Frontend Only (Zero Setup Required)

No installation, no Python, no Node — just open the file:

```bash
# Open directly in browser
start frontend\index.html

# OR serve via Python (recommended for Chrome)
cd frontend
python -m http.server 3000
# → http://localhost:3000
```

All 6 screens work fully without a backend (uses built-in mock data).

---

### ⚙️ Option 3 — Backend API

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

pip install -r requirements.txt
uvicorn main:app --reload
# API:      http://localhost:8000
# Swagger:  http://localhost:8000/docs
# ReDoc:    http://localhost:8000/redoc
```

---

### 🐳 Option 4 — Docker Full Stack

```bash
# Copy environment template
copy .env.example .env

# Start everything (backend + frontend + postgres + redis)
docker-compose up --build

# Frontend: http://localhost:3000
# Backend:  http://localhost:8000
# API docs: http://localhost:8000/docs
```

---

### 🧪 Option 5 — Run Tests

```bash
# Agent tests
cd agents
pip install pytest pytest-asyncio
python -m pytest tests/ -v

# Backend tests
cd backend
pip install pytest httpx
python -m pytest tests/ -v
```

---

### Prerequisites

| Requirement | Version | Purpose |
|-------------|---------|---------|
| Python | 3.10+ | Backend + Agents |
| Any modern browser | Latest | Frontend (zero setup) |
| Docker (optional) | 24+ | Full stack via compose |

### Environment Variables

Copy `.env.example` to `.env` and fill in your values:

```env
FOUNDRY_IQ_API_KEY=your_foundry_iq_key
DATABASE_URL=postgresql://user:password@localhost:5432/voxaria
REDIS_URL=redis://localhost:6379
OPENAI_API_KEY=your_openai_key
SECRET_KEY=your_jwt_secret
```

> The app works fully with mock data without any API keys — perfect for demo and judging.

---

## 🔮 Future Scope

| Roadmap Item | Description |
|--------------|-------------|
| 🗺️ **Richer Quests** | Expanded quest library with branching narrative trees |
| 🧙 **More Agent Personalities** | Speech therapy, motor rehabilitation, and cognitive training agents |
| 🌐 **Multilingual Accessibility** | Full support for non-English users |
| 📊 **Analytics Dashboard** | Clinician-facing dashboard for therapist oversight |
| 🧠 **Advanced Memory** | Emotional arc modeling and predictive recommendations |
| 📱 **Mobile-First** | Native iOS/Android with offline quest support |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ for recovery, voice, and the belief that every quest matters.**

*Voxaria: The Lost Voice Chronicles — where every quest reclaims a voice.*

[![GitHub](https://img.shields.io/badge/GitHub-Voxaria-181717?logo=github)](https://github.com/Mohansabariraja/voxaria-the-lost-voice-chronicles)

</div>
