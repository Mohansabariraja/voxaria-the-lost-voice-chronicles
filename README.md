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

The result: drop-off rates in digital rehabilitation tools are alarmingly high, and users who need sustained support the most are often the first to give up.

---

## ✨ The Solution — Voxaria

**Voxaria: The Lost Voice Chronicles** transforms recovery into a living fantasy epic.

Every session is a quest. Every milestone is a victory. Every word spoken is a step forward in a world that remembers you.

- 🗺️ **A fantasy adventure world** where each quest maps directly to real rehabilitation progress
- 🤖 **Multi-agent AI system** with specialized agents for questing, coaching, accessibility, and memory
- 🧠 **Microsoft Foundry IQ memory** that stores user preferences, emotional state, session history, and progress context — so the world grows with the user
- 📖 **Adaptive storytelling** that adjusts difficulty, tone, pacing, and narrative based on how the user is doing right now
- ♿ **Accessibility-first design** — voice input, screen reader support, high contrast, keyboard-first navigation — built in from the first line of code

---

## 🎮 Features

| Feature | Description |
|---------|-------------|
| 🤖 **Multi-Agent AI** | Specialized agents for quest guidance, emotional coaching, accessibility, and memory |
| 🗺️ **Adaptive Quests** | Story quests that adjust in real-time based on user ability, mood, and session history |
| 🧠 **Foundry IQ Memory** | Microsoft IQ-powered persistent memory that makes every session feel continuous |
| 📊 **Progress Tracking** | Visual milestones, XP system, and narrative achievements tied to real progress |
| ♿ **Accessibility First** | Voice input, screen reader support, keyboard navigation, and high contrast from day one |
| 🌍 **Fantasy Story World** | A rich, evolving narrative world that gives every task emotional and narrative meaning |
| 🎯 **Personalized Guidance** | AI coaching that adapts tone, pace, and complexity to each individual user |
| 🎤 **Voice-Friendly Interaction** | Designed for users with limited motor control or who are rebuilding verbal communication |
| 🔄 **Session Continuity** | Memory ensures users never lose their place — every return feels like a homecoming |
| 🏆 **Judge-Friendly Demo Flow** | Two-minute demo path designed to show the full experience clearly and memorably |

---

## ⚙️ How It Works

```
Step 1 → User enters the Voxaria world
         The system retrieves memory context from Foundry IQ.
         The interface personalizes itself immediately.

Step 2 → A quest is chosen or intelligently assigned
         The Quest Agent selects the right narrative challenge
         based on current ability, previous sessions, and emotional context.

Step 3 → AI agents respond in real-time
         Quest Agent drives the narrative.
         Coach Agent provides motivation and corrective guidance.
         Accessibility Agent ensures the interaction remains inclusive.
         Memory Agent records everything that matters.

Step 4 → Memory stores the session
         Foundry IQ captures preferences, achievements, emotional tone,
         and progress markers — ready for the next session.

Step 5 → The world adapts over time
         Future quests become more challenging, more personal, and more relevant.
         The narrative evolves. The AI remembers.

Step 6 → The user sees visible progress
         XP gained. Quests completed. Story advanced.
         Recovery made real.
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────┐
│         Frontend UI             │
│  (React / Next.js + Tailwind)   │
│  Voice Input | Quest Screen     │
│  Progress Dashboard | Chat UI   │
└──────────────┬──────────────────┘
               │ REST / WebSocket
┌──────────────▼──────────────────┐
│       API Layer / Backend       │
│    (FastAPI / Node.js)          │
│  Auth | Session | Routing       │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│      Agent Orchestrator         │
│   Routes intent to agents       │
├───────────┬──────────────┬──────┤
│           │              │      │
▼           ▼              ▼      ▼
[Quest   [Coach       [Access- [Memory
 Agent]   Agent]      ibility   Agent]
          │            Agent]   │
          └────────────────────►│
                                 │
┌───────────────────────────────►▼
│    Microsoft Foundry IQ Memory  │
│  (Persistent Context + Profile) │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│   Database / Logs / Progress    │
│   Store (PostgreSQL + Redis)    │
└─────────────────────────────────┘
```

| Layer | Responsibility |
|-------|---------------|
| **Frontend UI** | Quest screens, chat interface, voice input, progress dashboard, accessibility controls |
| **API Layer** | Authentication, session management, request routing, rate limiting |
| **Agent Orchestrator** | Intent classification, agent dispatch, response aggregation |
| **Quest Agent** | Narrative generation, difficulty calibration, story state management |
| **Coach Agent** | Motivational responses, corrective guidance, emotional tone adjustment |
| **Accessibility Agent** | Voice adaptation, contrast checking, cognitive load balancing |
| **Memory Agent** | Reading/writing Foundry IQ context, preference management, session logging |
| **Foundry IQ Memory** | Persistent user profile, session continuity, cross-session context |
| **Data Store** | Progress logs, achievement records, raw session data |

> 📐 See the full detailed architecture in [`docs/architecture.md`](docs/architecture.md)

---

## 🧠 Microsoft Foundry IQ Integration

> **This section is the heart of what makes Voxaria different.**

Most AI experiences start fresh every session. Voxaria doesn't.

### Why IQ Memory Matters

Rehabilitation is a long journey. A system that forgets you every session is not a rehabilitation partner — it's a vending machine. **Microsoft Foundry IQ memory changes that.**

### What Voxaria Remembers

| Memory Type | Example |
|-------------|---------|
| **Session History** | "You completed 3 quests last Tuesday. Your accuracy improved by 12%." |
| **User Preferences** | "High contrast mode preferred. Voice input enabled. Slow narrative pace." |
| **Emotional Context** | "Last session ended with frustration. Start this session gently." |
| **Progress Milestones** | "You are Level 4 — The Voice Seeker. You have reclaimed 47 words." |
| **Agent Decisions** | "Quest Agent chose easier quests after two difficult sessions." |
| **Narrative State** | "The Crystal Caves are unlocked. The Shadow Merchant remembers you." |

### How Memory Improves the Experience

- **Continuity** — Users return to exactly where they left off, emotionally and narratively
- **Personalization** — Agents adapt tone, pace, and content based on stored preferences
- **Rehabilitation efficacy** — Consistent AI partners are more effective than stateless tools
- **Emotional trust** — Users engage more deeply when the system clearly remembers them
- **Adaptive difficulty** — Memory of past performance directly informs future challenge level

### Why Judges Should Care

Foundry IQ memory is not a feature bolted on at the end. It is the **architectural spine of Voxaria**. Every agent reads from and writes to the memory layer. This makes Voxaria a genuinely memory-driven AI experience — not a conversational chatbot with a scroll-back log.

> 📖 Full integration documentation: [`docs/iq-memory.md`](docs/iq-memory.md)

---

## 🤖 GitHub Copilot Usage

GitHub Copilot was a core development accelerator throughout Voxaria's build:

- **Agent architecture generation** — Scaffolded multi-agent orchestration patterns, agent base classes, and dispatch logic
- **Backend API development** — FastAPI route generation, authentication middleware, and session management boilerplate
- **UI implementation** — React component generation, quest screen layouts, chat interface, and accessibility controls
- **Documentation** — Architecture diagrams, agent design descriptions, and accessibility guidelines
- **Debugging workflows** — Identifying async handling issues, memory race conditions, and agent response delays
- **Refactoring support** — Reorganizing agent logic, improving separation of concerns, and cleaning up prompt templates
- **Prompt improvement for demo quality** — Iterating on agent system prompts to improve narrative quality, emotional tone, and accessibility adaptability

> 📁 See all internal Copilot prompts used: [`prompts/copilot-prompts.md`](prompts/copilot-prompts.md)

---

## 🎬 Demo

### 2-Minute Judge Experience

> In two minutes, a judge will see:

| Minute | What Happens |
|--------|-------------|
| `0:00 – 0:20` | Home screen loads. Voxaria's world is immediately visible. The user's name, level, and last quest appear — pulled from Foundry IQ memory. |
| `0:20 – 0:45` | Quest selection. The AI recommends the next quest based on session history. The quest card expands with narrative context. |
| `0:45 – 1:15` | Agent chat begins. The Quest Agent speaks in character. The Coach Agent offers encouragement. The memory layer is visibly active. |
| `1:15 – 1:40` | Progress dashboard. XP earned. Milestones marked. The user's story arc is shown in visual form. |
| `1:40 – 2:00` | Victory screen. The narrative completes. Memory is saved. The world acknowledges the user's return — and promises to remember them next time. |

### Screenshots

> *(Replace placeholders with actual screenshots once the frontend is live)*

- `screenshots/01-home.png` — Landing screen with Foundry IQ context loaded
- `screenshots/02-quest-select.png` — Quest selection with AI recommendation overlay
- `screenshots/03-agent-chat.png` — Live multi-agent dialogue with role indicators
- `screenshots/04-memory-progress.png` — Memory dashboard showing stored context
- `screenshots/05-accessibility.png` — Accessibility panel with voice, contrast, and navigation options
- `screenshots/06-final-victory.png` — Quest victory screen with narrative completion

---

## 🏆 Why Voxaria Stands Out

Voxaria is **not a chatbot**. It is not an AI coach. It is not a gamified to-do list.

It is a living fantasy world where:

| Dimension | What Voxaria Does |
|-----------|------------------|
| 🌍 **World-Building** | Every interaction has narrative consequence — the world changes as the user progresses |
| 🤖 **Multi-Agent Intelligence** | Four specialized agents collaborate in real-time with distinct roles and shared memory |
| ♿ **Accessibility Impact** | Voice, contrast, cognitive load, and keyboard support are core — not add-ons |
| 🧠 **Memory-Driven Continuity** | Microsoft Foundry IQ makes every session feel like the next chapter of a personal story |
| ❤️ **Emotional Engagement** | Users invest in their character, their quests, and their recovery simultaneously |
| 📸 **Demo Value** | The product is visually compelling and tells its own story in under two minutes |

---

## 📁 Folder Structure

```
Voxaria/
├── README.md                    ← You are here
├── LICENSE                      ← MIT License
├── .gitignore
├── docs/
│   ├── architecture.md          ← Full system architecture
│   ├── agent-design.md          ← Agent roles and collaboration
│   ├── accessibility.md         ← Inclusive design documentation
│   ├── iq-memory.md             ← Microsoft Foundry IQ integration
│   └── demo-flow.md             ← 2-minute judge demo plan
├── screenshots/
│   ├── 01-home.png
│   ├── 02-quest-select.png
│   ├── 03-agent-chat.png
│   ├── 04-memory-progress.png
│   ├── 05-accessibility.png
│   └── 06-final-victory.png
├── demo-video/
│   └── demo-link.txt            ← Video demo link
├── frontend/                    ← React / Next.js application
├── backend/                     ← FastAPI backend server
├── agents/                      ← Multi-agent system code
├── assets/                      ← Fonts, icons, images
└── prompts/
    └── copilot-prompts.md       ← GitHub Copilot development prompts
```

---

## 🚀 Setup

### Prerequisites

```bash
Node.js >= 18
Python >= 3.10
PostgreSQL >= 14
Redis >= 7
Microsoft Foundry IQ API credentials
```

### Frontend

```bash
cd frontend
npm install
npm run dev
# Runs on http://localhost:3000
```

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
# Runs on http://localhost:8000
```

### Agents

```bash
cd agents
pip install -r requirements.txt
python orchestrator.py
# Connects to backend via internal WebSocket
```

### Environment Variables

```env
# .env
FOUNDRY_IQ_API_KEY=your_foundry_iq_key
DATABASE_URL=postgresql://user:password@localhost:5432/voxaria
REDIS_URL=redis://localhost:6379
OPENAI_API_KEY=your_openai_key
SECRET_KEY=your_jwt_secret
```

---

## 🔮 Future Scope

| Roadmap Item | Description |
|--------------|-------------|
| 🗺️ **Richer Quests** | Expanded quest library with branching narrative trees and co-op quest modes |
| 🧙 **More Agent Personalities** | Domain-specific agents for speech therapy, motor rehabilitation, and cognitive training |
| 🌐 **Multilingual Accessibility** | Full support for non-English users with culturally adapted quest narratives |
| 📊 **Analytics Dashboard** | Clinician-facing dashboard for therapist oversight and session review |
| 🧠 **Advanced Memory Personalization** | Deeper Foundry IQ integration with emotional arc modeling and predictive recommendations |
| 📱 **Mobile-First Experience** | Native iOS/Android applications with offline quest support and voice-first interaction |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ for recovery, voice, and the belief that every quest matters.**

*Voxaria: The Lost Voice Chronicles — where every quest reclaims a voice.*

[![GitHub](https://img.shields.io/badge/GitHub-Voxaria-181717?logo=github)](https://github.com/Mohansabariraja/voxaria-the-lost-voice-chronicles)

</div>
