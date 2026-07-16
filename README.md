<div align="center">

### *Every Quest Reclaims a Voice.*
**Every quest restores more than progress — it restores voice, confidence, and continuity.**

> An **accessibility-first, multi-agent fantasy rehabilitation game** powered by Microsoft Foundry IQ memory, **Matter.js voice physics**, and adaptive AI storytelling.

[![License: MIT](https://img.shields.io/badge/License-MIT-gold.svg)](LICENSE)
[![Microsoft IQ](https://img.shields.io/badge/Microsoft-Foundry%20IQ-0078D4?logo=microsoft)](docs/iq-memory.md)
[![GitHub Copilot](https://img.shields.io/badge/Built%20with-GitHub%20Copilot-6e40c9?logo=github)](prompts/copilot-prompts.md)
[![Accessibility](https://img.shields.io/badge/Design-Accessibility%20First-2ecc71)](docs/accessibility.md)
[![Multi-Agent](https://img.shields.io/badge/AI-Multi--Agent%20System-ff6b35)](docs/agent-design.md)
[![Physics](https://img.shields.io/badge/Physics-Matter.js%20Engine-06b6d4)](docs/physics-engine.md)
[![Frontend](https://img.shields.io/badge/Frontend-Working%20Demo-blueviolet)](frontend/index.html)
[![Backend](https://img.shields.io/badge/Backend-FastAPI-009688?logo=fastapi)](backend/main.py)

---

> 🏆 **If a judge reviews fifty projects, Voxaria should be the one they still remember an hour later.**

---

### 🎬 Demo Video
> 📽️ **[▶ Watch the Full Demo](demo-video/demo-link.txt)** — See Voxaria in action: quest selection, voice physics, agent dialogue, memory recall, and accessibility-first design.

---

### 📸 Screenshots
| Home + Physics Features | 3-Act Quest Arc | Agent Chat + Physics |
|:-----------------------:|:---------------:|:--------------------:|
| ![Home](screenshots/01-home.png) | ![Quests](screenshots/02-quest-select.png) | ![Agent](screenshots/03-agent-chat.png) |

| Memory & Progress | Physics Skills Dashboard | Victory Screen |
|:-----------------:|:------------------------:|:--------------:|
| ![Memory](screenshots/04-memory-progress.png) | ![Physics](screenshots/05-accessibility.png) | ![Victory](screenshots/06-final-victory.png) |

| Act I — Crystal Caves | Act II — Shadow Market | Act III — Hush Throne |
|:---------------------:|:----------------------:|:---------------------:|
| ![Act1](assets/scenes/act1-crystal-caves.png) | ![Act2](assets/scenes/act2-shadow-market.png) | ![Act3](assets/scenes/act3-hush-throne.png) |

</div>

---

## 🔥 The Problem
Rehabilitation is hard. The tools that support it are often harder.

- **Motivation collapses fast.** Repetitive exercises feel mechanical and meaningless.
- **Progress is invisible.** Users don't see how far they've come, only how far they have left to go.
- **AI coaches feel cold.** Most tools are functional but emotionally flat — they don't remember you, your story, or your journey.
- **Accessibility is an afterthought.** Voice-friendly interfaces, screen-reader support, and low-cognitive-load UX are rarely built in from day one.
- **There is no narrative.** Recovery without story is endurance without purpose. Users disengage because nothing feels meaningful.
- **Physics of voice is invisible.** Users have no way to *see* their voice working — breath, pitch, articulation are all abstract until now.

---

## ✨ The Solution — Voxaria
**Voxaria: The Lost Voice Chronicles** transforms recovery into a living fantasy epic where **voice physics are the magic**.

- 🗺️ **A 3-act fantasy adventure world** where each quest maps directly to real rehabilitation progress
- ⚡ **Matter.js voice physics engine** — breath is wind, plosives are impulses, pitch builds rollercoaster tracks in real time
- 🤖 **Multi-agent AI system** with specialized agents for questing, coaching, accessibility, and memory
- 🧠 **Microsoft Foundry IQ memory** that stores user preferences, emotional state, session history, and progress context
- 📖 **Adaptive storytelling** that adjusts difficulty, tone, pacing, and narrative based on user state
- 🦋 **Lumira — your companion familiar** whose animation state reflects your exercise performance
- 👤 **Protagonist identity** — you are the Voice Keeper, cursed by the Hush, reclaiming one word at a time
- ♿ **Accessibility-first design** — voice input, screen reader support, high contrast, keyboard-first — built in from the first line of code

---

## ⚡ Voice Physics Engine — *The Core Innovation*

> **Physics here doesn't mean Mario-style platforming. Physics IS the rehabilitation exercise, made visible.**

| Physics Mode | Voice Skill Trained | How It Works |
|---|---|---|
| 🌬️ **Breath → Wind Force** | Breath support / sustained phonation | Mic amplitude → Matter.js wind force → ember/glider moves across screen |
| 💥 **Plosives → Impulse** | Consonant articulation (P/B/T/D/K/G) | Amplitude spike detection → `Body.applyForce()` → catapult launch |
| 🎢 **Pitch → Rollercoaster** | Prosody / intonation variation | Pitch contour sampled → canvas spline track built in real time |
| ✨ **Breath → Fluid Sim** | Breathing regulation / calm-down | Inhale/exhale rhythm → particle fluid simulation |
| ⚡ **Combined** | Full voice integration (Act III) | All modes simultaneously — the Hush Throne's final challenge |

### Physics Stack
```
Web Audio API (mic input)
  ↓ amplitude / pitch / rhythm
VoxariaPhysicsEngine (frontend JS)
  ↓ force vectors / impulses / splines
Matter.js 0.19 (physics simulation)
  ↓ rendered onto canvas overlay
QuestAgent.physics_params (backend schema)
  ↓ force_scale / mode / spawn_conditions
Orchestrator → Frontend → Matter.js loop
```

**Why Matter.js?** Lightweight (< 100KB), drops straight into the existing vanilla JS frontend without any build tools, provides a full rigid-body engine with `Body.applyForce()`, constraints, and collision events — exactly what breath, plosive, and pitch mechanics need.

---

## 🦋 Lumira — Your Companion Familiar

Lumira is a moth-like familiar whose appearance and animation are driven by your voice physics performance:

| Mood State | Lumira Mood Score | What Triggers It |
|---|---|---|
| **Cautious** | 0–24 | First session, early exercises |
| **Curious** | 25–49 | Consistent engagement, first challenge complete |
| **Joyful** | 50–74 | Strong physics scores, breath sustain records |
| **Radiant** | 75–100 | Quest completions, Act milestones |

Lumira is rendered as an animated SVG on a canvas element in the chat sidebar. Her wing flutter rate, glow color, antenna spark, and particle trail intensity all scale with mood. She is the visual heartbeat of your session — an emotional mirror of your vocal progress.

The Memory Agent persists Lumira's mood state across sessions. She remembers your best moments and celebrates them.

---

## 📖 3-Act Story Arc — The Lost Voice Chronicles

### Act I — The Awakening
*Find that your voice still exists*

| Quest | Physics Mode | Skill Trained |
|---|---|---|
| 🔮 Crystal Caves | 🌬️ Breath | Sustained phonation, vowel duration |
| 🌊 Whispering Shore | 🌬️ Gentle Breath | Breath rhythm, steady tone |

### Act II — The Shadow Market
*Trade, negotiate, rediscover words*

| Quest | Physics Mode | Skill Trained |
|---|---|---|
| 🪞 Mirror Valley | 🎢 Pitch | Prosody, intonation variation |
| 🏪 Shadow Market | 💥 Plosive | Consonant articulation, crisp bursts |

### Act III — The Hush Throne
*Final confrontation — all skills combined*

| Quest | Physics Mode | Skill Trained |
|---|---|---|
| ⛰️ Echoing Peaks | ⚡ Combined | Breath + pitch + plosive together |
| 👑 Hush Throne (Final) | ⚡ Combined | Full voice integration, narrative climax |

### The Protagonist
You are the **Voice Keeper** — the last speaker in a world silenced by the Hush. Your voice was sealed away, one word at a time. Every quest reclaims a stolen word. Every exercise is an act of reclamation. At onboarding, you choose your name and a sigil (🔮 ⚡ 🌙 🔥 🌿). These are reflected in the navbar, memory panel, and agent responses throughout.

---

## 🎮 Features
| Feature | Description |
|---------|-------------|
| ⚡ **Matter.js Physics** | Real-time voice-driven physics simulation across 5 modes |
| 🦋 **Lumira Companion** | Animated moth familiar whose state mirrors your performance |
| 👤 **Protagonist Identity** | Named Voice Keeper, custom sigil, persistent across sessions |
| 📖 **3-Act Story Arc** | Act-gated quests with real narrative stakes and boss mechanics |
| 🤖 **Multi-Agent AI** | Quest, Coach, Accessibility, and Memory agents in real-time |
| 🗺️ **Adaptive Quests** | Story quests that adjust based on user ability, mood, and session history |
| 🧠 **Foundry IQ Memory** | Microsoft IQ-powered persistent memory for true session continuity |
| 📊 **Physics Skills Dashboard** | Breath, Plosive, Pitch, and Rhythm skill bars tracked separately |
| ♿ **Accessibility First** | Voice input, screen reader, keyboard navigation, high contrast — built-in |
| 🌍 **Fantasy Story World** | 6 quests, 3-act arc, real antagonist (the Hush Throne) |
| 🎤 **Web Speech API** | Hands-free quest navigation and voice input |
| 🎉 **Confetti Celebrations** | Particle confetti on quest completion |

---

## ⚙️ How It Works
```
Step 1 → User enters Voxaria
         Onboarding modal: name + sigil selection
         Foundry IQ memory retrieves existing chronicle
         Interface personalises: Lumira's mood, last quest, unlocked acts

Step 2 → A quest is chosen from the 3-Act Arc
         Quest Agent selects narrative + emits physics_params
         Orchestrator distributes physics_params to frontend
         Matter.js initialises the correct physics mode

Step 3 → The physics exercise begins
         Mic input → Web Audio API → amplitude/pitch analysis
         Physics values → Matter.js forces/impulses/splines
         Lumira's animation updates in real time

Step 4 → AI agents respond in real-time
         Quest Agent drives narrative + challenge prompts
         Coach Agent provides motivation + corrective guidance
         Accessibility Agent ensures inclusive interaction
         Memory Agent records physics_score + Lumira mood

Step 5 → Memory stores the session
         Foundry IQ captures physics performance, act progress,
         Lumira state, emotional tone — ready for next session

Step 6 → The user sees visible physics progress
         Breath Sustain / Plosive Clarity / Pitch Variation / Rhythm bars
         XP gained. Quests completed. Act II unlocked. Story advanced.
```

---

## 🏗️ Architecture
```
┌─────────────────────────────────────────────────────┐
│                    Frontend UI                       │
│           (Vanilla HTML/CSS/JS)                      │
│  Voice Input | 3-Act Quest Screen | Physics Canvas  │
│  Lumira Familiar | Progress Dashboard | Chat UI     │
└──────────────────────┬──────────────────────────────┘
                       │ REST / WebSocket
┌──────────────────────▼──────────────────────────────┐
│                API Layer / Backend                   │
│             (FastAPI — Python 3.10+)                 │
│      Auth | Session | Quest | Physics Routes        │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│               Agent Orchestrator                     │
│    Intent classification + parallel agent dispatch  │
│    physics_params routing → frontend Matter.js       │
├──────────┬────────────┬────────────┬────────────────┤
│          │            │            │                 │
▼          ▼            ▼            ▼                 │
[Quest   [Coach    [Access-   [Memory               │
 Agent]   Agent]   ibility     Agent]               │
  │                 Agent]       │                    │
  │  physics_params               │                    │
  │  ↓ mode, force_scale          │                    │
  │  ↓ impulse_threshold          │                    │
  │  ↓ track_seed                 │                    │
  ▼                               ▼                    │
[Matter.js Frontend Layer]  [Foundry IQ Memory]       │
 Breath / Plosive / Pitch    Persistent Context       │
 Fluid / Combined modes      + Lumira State           │
                             + Physics Scores         │
└──────────────────────────────────────────────────────┘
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
| **Physics Performance** | "Breath sustain: 68%. Plosive clarity: 45%. Pitch variation: 52%." |
| **Lumira State** | "Lumira was Joyful at session end — she'll remember your best moment." |
| **User Preferences** | "High contrast off. Voice input on. Slow narrative pace." |
| **Emotional Context** | "Last session ended with frustration. Start this session gently." |
| **Progress Milestones** | "You are Level 4 — The Voice Seeker. You have reclaimed 47 words." |
| **Agent Decisions** | "Quest Agent chose easier quests after two difficult sessions." |
| **Narrative State** | "Crystal Caves cleared. Act II unlocked. Shadow Market remembers you." |
| **Protagonist Identity** | "Voice Keeper — Sigil: 🔮 — Name: [user chosen]" |

> 📖 Full integration documentation: [`docs/iq-memory.md`](docs/iq-memory.md)

---

## 🏆 Why Voxaria Stands Out
| Dimension | What Voxaria Does |
|-----------|------------------|
| ⚡ **Physics Innovation** | Voice IS the physics input — breath forces, plosive impulses, pitch splines. Not bolted on. Native. |
| 🦋 **Living Companion** | Lumira evolves across sessions, mirrors performance, and celebrates milestones |
| 📖 **Real Story Arc** | 3 acts, a named protagonist, a real antagonist (the Hush), act-gated progression |
| 🌍 **World-Building** | Every interaction has narrative consequence — the world changes as the user progresses |
| 🤖 **Multi-Agent Intelligence** | Four specialized agents collaborate in real-time with distinct roles |
| ♿ **Accessibility Impact** | Voice, contrast, cognitive load, keyboard — core, not add-ons |
| 🧠 **Memory-Driven Continuity** | Foundry IQ makes every session feel like the next chapter of a personal story |
| ❤️ **Emotional Engagement** | Users invest in their character, familiar, quests, and recovery simultaneously |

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
│   ├── physics-engine.md             ← Matter.js physics engine docs [NEW]
│   └── demo-flow.md                  ← 2-minute judge demo plan
├── screenshots/                      ← 8 demo screenshots
├── assets/
│   ├── scenes/                       ← AI-generated scene art [NEW]
│   │   ├── act1-crystal-caves.png    ← Act I scene illustration
│   │   ├── act2-shadow-market.png    ← Act II scene illustration
│   │   └── act3-hush-throne.png      ← Act III scene illustration
│   └── familiar/
│       └── lumira-moth.png           ← Lumira familiar concept art [NEW]
├── demo-video/
│   └── demo-link.txt
├── frontend/
│   ├── index.html                    ← ✅ COMPLETE ENHANCED UI
│   │   ├── Onboarding modal          ← Voice Keeper identity [NEW]
│   │   ├── 3-Act quest arc           ← Act I/II/III with scene art [NEW]
│   │   ├── Matter.js physics canvas  ← Breath/plosive/pitch sims [NEW]
│   │   ├── Lumira familiar canvas    ← Animated companion [NEW]
│   │   ├── Physics skills dashboard  ← Breath/Plosive/Pitch/Rhythm [NEW]
│   │   └── Breathing calm-down       ← Fluid particle sim [NEW]
│   └── README.md
├── backend/
│   ├── main.py                       ← ✅ FastAPI backend (all routes)
│   ├── requirements.txt
│   └── README.md
├── agents/
│   ├── __init__.py
│   ├── base_agent.py                 ← Abstract agent base class
│   ├── quest_agent.py                ← ✅ ENHANCED — physics_params schema [UPDATED]
│   ├── coach_agent.py                ← Coach Agent (motivation + emotion)
│   ├── accessibility_agent.py        ← Accessibility Agent
│   ├── memory_agent.py               ← Memory Agent (Foundry IQ R/W)
│   ├── orchestrator.py               ← ✅ ENHANCED — physics_params routing [UPDATED]
│   ├── requirements.txt
│   └── README.md
└── prompts/
    └── copilot-prompts.md
```

---

## 🚀 Quick Start

### ⚡ Option 1 — Frontend Only (Zero Setup)
```bash
# Open directly in browser — all 6 screens + physics work without backend
start frontend\index.html

# OR serve (recommended for Chrome mic permissions)
cd frontend
python -m http.server 3000
# → http://localhost:3000
```
> 📝 On first load: onboarding modal appears for name + sigil selection. Click mic button in chat to activate voice physics.

### ⚙️ Option 2 — Full Stack
```bash
# Windows one-click
start.bat

# Backend API
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
# API:      http://localhost:8000
# Swagger:  http://localhost:8000/docs
```

### 🐳 Option 3 — Docker
```bash
copy .env.example .env
docker-compose up --build
```

---

## 🎬 2-Minute Demo Flow

| Time | What Happens |
|------|-------------|
| `0:00 – 0:15` | Onboarding modal: name entry + sigil selection. Foundry IQ memory loads. |
| `0:15 – 0:30` | Home screen: physics feature showcase, Lumira introduction visible. |
| `0:30 – 0:50` | Quest selection: 3-act arc with scene art. Act I → Crystal Caves. |
| `0:50 – 1:20` | Chat + breath physics: ember moves with voice. Lumira animates. Agents respond. |
| `1:20 – 1:40` | Progress dashboard: physics skills bars, IQ memory panel, milestones. |
| `1:40 – 2:00` | Victory screen: confetti, coach recall from memory, Lumira radiant. |

> 📋 Full demo plan: [`docs/demo-flow.md`](docs/demo-flow.md)

---

## 🔮 Future Scope
| Roadmap Item | Description |
|--------------|-------------|
| 🌐 **Rapier.js Upgrade** | Rust/WASM physics for higher body counts in Act III |
| 📱 **Mobile-First** | Touch-based breath detection via accelerometer |
| 🗺️ **Branching Narrative** | NPC dialogue trees that remember past choices via Foundry IQ |
| 🧙 **More Agent Personalities** | Motor rehabilitation, cognitive training, multilingual agents |
| 📊 **Clinician Dashboard** | Therapist-facing analytics with physics performance export |
| 🏆 **Multiplayer Quests** | Group voice exercises — synchronised breath physics |

---

## 📄 License
Licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with ❤️ for recovery, voice, and the belief that every quest matters.**

*Voxaria: The Lost Voice Chronicles — where every quest reclaims a voice.*

[![GitHub](https://img.shields.io/badge/GitHub-Voxaria-181717?logo=github)](https://github.com/Mohansabariraja/voxaria-the-lost-voice-chronicles)

</div>
