# Voxaria — GitHub Copilot Prompts

Internal development prompts used throughout Voxaria's build with GitHub Copilot.

These prompts are documented here to demonstrate the depth and intentionality of AI-assisted development and to serve as a reference for extending the codebase.

---

## Agent Architecture

### Generate Agent Base Class

```
Generate a Python abstract base class for a multi-agent system.
Each agent should have:
- An async `run(context: dict) -> str` method
- Access to a shared memory context payload
- A name and role property
- A structured logging hook
- Error handling that returns a fallback response rather than raising
```

### Generate Agent Orchestrator

```
Build an async Python orchestrator class that:
- Receives a user message and session context
- Classifies intent into: [quest, coaching, accessibility, memory]
- Dispatches to the appropriate agent(s) based on intent
- Supports parallel dispatch using asyncio.gather
- Merges agent responses into a single output dict
- Triggers the Memory Agent after every interaction
```

### Generate Quest Agent Prompt Template

```
Write a system prompt for an AI agent that acts as a fantasy quest narrator.
The agent should:
- Speak in rich, epic fantasy language
- Reference the user's current story arc and level from memory context
- Generate quest challenges appropriate to the user's ability level
- Adjust narrative difficulty if memory shows recent struggle
- Return structured output: {narrative: str, challenge: str, world_state_update: dict}
```

### Generate Coach Agent with Emotional Awareness

```
Write a Python class for a coaching AI agent that:
- Reads emotional_context from a memory payload
- Selects encouragement style: [energetic | gentle | celebratory]
- Detects frustration signals in user input (short responses, repeated errors)
- Generates personalized motivational messages using LLM
- Never sounds generic or scripted
```

---

## Backend API Development

### Build FastAPI Quest Router

```
Create a FastAPI router for quest management:
- POST /quests/start — starts a new quest session, returns quest state
- GET /quests/{quest_id}/state — returns current quest state
- POST /quests/{quest_id}/respond — processes user response, returns agent output
- POST /quests/{quest_id}/complete — marks quest complete, triggers memory write
Include JWT auth dependency on all routes.
```

### Create Memory-Aware Session Handler

```
Build a FastAPI dependency that:
- Extracts user_id from JWT token
- Fetches memory context from Foundry IQ API at session start
- Injects memory context into every request's state object
- On session end, writes session delta back to Foundry IQ asynchronously
- Falls back to Redis cache if Foundry IQ is unavailable
```

### Build WebSocket Agent Stream Handler

```
Create a FastAPI WebSocket endpoint that:
- Accepts a session_id and user_id on connect
- Streams agent responses in real-time as they are generated
- Labels each message chunk with the generating agent's name
- Handles reconnections gracefully, restoring session state from Redis
- Closes cleanly with a session summary message
```

---

## UI Implementation

### Build Responsive Quest UI

```
Create a React component for a quest screen that:
- Displays narrative text with a typewriter animation effect
- Shows an XP bar and current level prominently
- Includes a voice input button with recording state animation
- Has a text input fallback below the voice button
- Is fully keyboard navigable
- Applies high contrast styles when user preference is set
- Animates quest card entry with Framer Motion
```

### Create Agent Chat Interface

```
Build a React chat component that:
- Renders messages grouped by agent role (Quest | Coach | Accessibility)
- Shows a colored avatar and role badge for each agent
- Animates new messages in from the right (agent) or left (user)
- Supports voice input with a visual waveform indicator
- Has a "Who is speaking?" tooltip that explains each agent's role
- Automatically scrolls to the latest message
```

### Build Progress Dashboard Component

```
Create a React dashboard page that:
- Shows XP total and level with an animated progress bar
- Renders a line chart of speech accuracy across the last 10 sessions
- Displays earned milestone badges in a trophy shelf layout
- Shows a timeline of completed quests in chronological order
- Includes a "What the system remembers" panel with plain-language memory display
- Is responsive and works on mobile viewports
```

---

## Accessibility

### Write Accessibility Checks for Agent Responses

```
Create a Python function that takes an agent response string and:
- Checks the reading level (target: Grade 8 or below for default mode)
- Detects sentences longer than 20 words and splits them
- Ensures no jargon or technical terms are present
- Returns a simplified version if the original fails any check
- Logs a record of simplifications applied
```

### Generate ARIA Labels for Quest UI

```
For the following UI elements, generate appropriate ARIA attributes:
- Quest start button (dynamic label based on quest name)
- Voice input button (changes label based on recording state)
- XP progress bar (includes current value and maximum)
- Agent message list (live region for screen reader announcements)
- Accessibility panel toggle button
```

---

## Demo Screens

### Produce Home Screen with Memory Context

```
Design a React home screen that:
- Displays a fantasy world map as the background
- Shows a welcome card with: hero name, level, last quest, days active
- Has an animated "Memory Loaded" indicator that appears briefly on load
- Includes a large "Continue Your Quest" CTA button
- Shows last session date and XP since last visit
- Uses dark fantasy color palette with gold and deep blue accents
```

### Design Victory Screen

```
Create a React victory screen that:
- Animates in with a particle burst effect
- Shows the quest name, XP earned, and new total XP
- Displays Coach Agent's closing message in a styled quote card
- If a new area is unlocked, shows a world map reveal animation
- Ends with a "Your journey has been remembered" line with a memory save icon
- Has a prominent "Next Quest" button and a secondary "View Progress" button
```

---

## Documentation

### Improve README Clarity

```
Review the following README section and rewrite it to be:
- Shorter (under 80 words)
- More confident and competition-ready in tone
- Scannable with bold phrases on key terms
- Free of technical jargon in the opening paragraphs
- Clearly differentiated from other AI game projects
Preserve all section headers and do not remove technical diagrams.
```

### Generate Architecture Diagram Explanation

```
Given this ASCII architecture diagram [paste diagram], write a table that:
- Lists each system layer
- Describes its primary responsibility in one sentence
- Notes which agents or services it connects to
Keep each description under 20 words.
```

---

## Debugging Workflows

### Debug Async Agent Race Condition

```
I have an asyncio orchestrator that dispatches to Quest Agent and Coach Agent in parallel
using asyncio.gather. Sometimes the responses arrive out of order and the merged response
is incoherent. Help me identify the race condition and propose a fix that preserves
parallel execution while ensuring response ordering.
```

### Fix Memory Write Blocking Main Thread

```
My Foundry IQ memory write is currently happening synchronously at the end of each
request, adding ~300ms to every response. Refactor the write to happen asynchronously
using Celery so it does not block the main response path.
Preserve the ability to await the write result in tests.
```

---

## Refactoring

### Improve Separation of Agent Concerns

```
Review the following agent code [paste code]. The Quest Agent is currently handling
both narrative generation AND progress tracking. Separate these concerns:
- Quest Agent: narrative only
- Memory Agent: all progress tracking
Show the refactored version with clear interfaces between the two agents.
```

### Clean Up Prompt Templates

```
I have 4 agent system prompts that each start with a 3-paragraph backstory. This is
making token usage expensive. Refactor each prompt to:
- Put core role and persona in the first 2 sentences
- Move detailed instructions to a structured list
- Remove redundant repetition across all 4 prompts
- Keep the fantasy tone intact
Target: max 200 tokens per prompt.
```
