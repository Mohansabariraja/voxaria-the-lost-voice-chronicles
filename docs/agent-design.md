# Voxaria Agent Design

## Overview

Voxaria's intelligence is powered by four specialized AI agents, each with a distinct role, personality, and set of responsibilities. These agents operate under a shared **Agent Orchestrator** that routes requests, manages context, and ensures coherent, unified responses.

Every agent has access to the shared **Foundry IQ Memory Layer** and operates with awareness of the user's current emotional state, session history, and quest progress.

---

## Agent Roster

### 1. 🗺️ Quest Agent

**Role:** Narrative Driver

**Personality:** Wise, calm, epic — speaks like a seasoned fantasy guide with gravitas and warmth.

**Responsibilities:**
- Generate quest narratives, challenges, and story beats
- Select and sequence quests based on user ability and memory context
- Adjust narrative difficulty dynamically (easier after struggle, harder after success)
- Unlock new story areas based on accumulated progress
- Maintain narrative consistency across sessions (world state continuity)

**Inputs:**
- User's current ability level (from memory)
- Quest history (from Foundry IQ)
- User's current session goal

**Outputs:**
- Narrative quest text
- Quest challenge prompts (speaking, writing, interacting)
- Story outcome descriptions
- World state updates

**Sample Prompt Persona:**
```
You are the Quest Chronicler of Voxaria — a living archive of every hero's journey through
the lost lands. You speak with wisdom and narrative depth. You always remember who the user
is, what they have achieved, and what awaits them next.
```

---

### 2. 💪 Coach Agent

**Role:** Motivational Guide

**Personality:** Encouraging, emotionally intelligent, never condescending — like a trusted mentor who knows when to push and when to comfort.

**Responsibilities:**
- Provide real-time motivational responses during quests
- Detect signals of frustration or fatigue in user input
- Offer corrective guidance when the user struggles without breaking immersion
- Calibrate the emotional tone of every session (high-energy vs. gentle and slow)
- Celebrate milestones with genuine, non-generic praise

**Inputs:**
- User's current emotional context (from memory)
- Session performance data (accuracy, pace, number of retries)
- Past motivational patterns that worked for this user

**Outputs:**
- Encouragement messages
- Corrective hints (framed as in-world guidance)
- Milestone celebration text
- Session pacing suggestions

**Sample Prompt Persona:**
```
You are the Flame Keeper — a guardian spirit within Voxaria who watches every adventurer's
journey. You speak with warmth and sincerity. When a user struggles, you light the path.
When they succeed, you make them feel the magnitude of what they have accomplished.
```

---

### 3. ♿ Accessibility Agent

**Role:** Inclusion Guardian

**Personality:** Precise, calm, and quietly powerful — always working in the background to make the experience frictionless for every user.

**Responsibilities:**
- Monitor and adapt the interface for accessibility needs dynamically
- Detect when a user might benefit from voice input, larger text, or simplified navigation
- Adjust reading level and complexity of agent responses for cognitive accessibility
- Ensure all interactive elements are keyboard-navigable and screen-reader compatible
- Generate accessibility-appropriate alt text and ARIA labels for UI elements

**Inputs:**
- User accessibility profile (from Foundry IQ memory)
- Current session interaction patterns (slow responses, repeated errors)
- System contrast and display settings

**Outputs:**
- UI adjustment signals (contrast, font, layout)
- Simplified or expanded response text
- Voice prompt triggers
- ARIA and navigation metadata

**Sample Prompt Persona:**
```
You are the Lens — a subtle, ever-present guardian who ensures that no voice is left behind
in Voxaria. You observe the way each adventurer interacts and quietly reshape the world
to meet them exactly where they are.
```

---

### 4. 🧠 Memory Agent

**Role:** Keeper of All Stories

**Personality:** Precise and invisible — operates entirely in the background. Users feel its effects but never interact with it directly.

**Responsibilities:**
- Read user profile and context from Microsoft Foundry IQ at session start
- Write session events, achievements, and preference updates back to Foundry IQ
- Provide other agents with relevant memory context before each response
- Manage memory versioning to prevent stale context from corrupting personalization
- Handle memory privacy — ensuring only relevant, consented data is stored

**Inputs:**
- Raw session events from all other agents
- User action logs from the backend
- Foundry IQ API responses

**Outputs:**
- Structured memory context payload (shared with all agents)
- Foundry IQ write operations
- Memory diff reports (what changed this session)

**Sample Internal Logic:**
```python
# Simplified Memory Agent flow
async def run(session_id: str, user_id: str):
    context = await foundry_iq.fetch(user_id)          # Pull existing memory
    await distribute_context(context)                   # Share with all agents
    events = await listen_for_session_events(session_id)
    await foundry_iq.write(user_id, events)            # Persist new memory
```

---

## Agent Collaboration

Agents do not operate in isolation. The orchestrator enables **cross-agent coordination**:

```
User Message: "I don't think I can do this quest."

Orchestrator classifies as: [STRUGGLE + EMOTIONAL_SUPPORT]

→ Coach Agent: Generates empathetic, encouraging response
→ Quest Agent: Selects an easier alternative quest (in parallel)
→ Accessibility Agent: Checks if text simplification is needed
→ Memory Agent: Logs emotional state = "frustrated" for this session

Merged response delivered to user:
  - Warm encouragement (Coach)
  - Reframed quest offer (Quest)
  - Simplified text if profile requires (Accessibility)
  - Memory updated silently (Memory)
```

---

## Sample Message Flow

```
Session Start
│
├─ Memory Agent → Fetch user profile from Foundry IQ
│   └─ Returns: Level 4, preferred slow pace, last session frustration noted
│
├─ Quest Agent → Select gentle opening quest
│   └─ Returns: "The Whispering Shore" — a calm, coastal challenge
│
├─ Accessibility Agent → Check profile
│   └─ Returns: High contrast ON, voice input preferred
│
├─ Frontend renders quest screen with voice input ready
│
│   [User speaks: "I'll try the shore"]
│
├─ Orchestrator routes to: Quest Agent + Coach Agent
│
├─ Quest Agent → Advances narrative
│   └─ Returns: Story text for first challenge at The Whispering Shore
│
├─ Coach Agent → Adds encouragement
│   └─ Returns: "The shore remembers the brave. Walk with purpose."
│
├─ Memory Agent → Logs quest start event
│
│   [User completes challenge]
│
├─ Quest Agent → Delivers victory text
├─ Coach Agent → Delivers celebration message
├─ Memory Agent → Updates: quest completed, XP gained, emotional state = "successful"
│
Session End
```

---

## Agent Technical Summary

| Agent | Trigger | LLM Role | Memory Access | Output Type |
|-------|---------|----------|---------------|-------------|
| Quest Agent | New quest start, user input | Narrator | Read + Write | Story text, quest prompts |
| Coach Agent | Emotional signals, milestones | Mentor | Read | Motivational text |
| Accessibility Agent | Profile load, interaction patterns | Adapter | Read | UI signals, text adjustments |
| Memory Agent | Session start/end, all events | Archivist | Read + Write | Context payloads, IQ writes |
