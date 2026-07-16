# Voxaria — Judge Demo Flow

## Objective

This document defines the **2-minute judge demo plan** for Voxaria: The Lost Voice Chronicles.

The demo is designed to be:
- **Immediately compelling** — no context needed in the first 10 seconds
- **Clearly differentiated** — judges should understand within 60 seconds why Voxaria is unique
- **Emotionally resonant** — the experience should feel human, not mechanical
- **Technically impressive** — Foundry IQ memory, multi-agent coordination, and accessibility features should all be visible

---

## The 2-Minute Judge Demo

### Minute 0:00 – 0:20 | The Home Screen — Memory Lands First

**What to show:**
Open the Voxaria home screen.

The screen renders immediately with **personalized context** already loaded:
- The user's hero name: *"Welcome back, Voice Seeker."*
- Current level: **Level 4 — The Voice Seeker**
- Last quest recalled: *"Last time: The Silent Tower — Completed"*
- A soft glow animation and the fantasy world map visible behind the UI

**What judges will notice:**
> This is not a blank login screen. This is a world that *remembers you*. Foundry IQ memory is visible in the first 5 seconds.

**Talking point:**
> "This is Microsoft Foundry IQ memory in action. The system fetched the user's full profile before the first frame rendered. No setup. No re-introduction."

---

### Minute 0:20 – 0:45 | Quest Selection — AI Recommends, Not Randomizes

**What to show:**
Navigate to Quest Selection.

The Quest Agent has surfaced a **recommended quest**:
- Quest card expands with narrative preview: *"The Crystal Caves await. Darkness has gathered. Your voice is the only light."*
- A "Recommended for you" badge — explained: *"Based on your last 3 sessions."*
- Alternative quests visible but secondary

**What judges will notice:**
> The AI isn't presenting a static list. It's making a personalized recommendation backed by session history.

**Talking point:**
> "The Quest Agent read the memory layer. It knows the user's performance trend, their last emotional state, and their current story arc. It served the right quest — not just any quest."

---

### Minute 0:45 – 1:25 | Physics-Driven Rehabilitation Gameplay

**What to show:**
Enter the "Crystal Caves" quest. The agent chat interface opens alongside the **Matter.js Physics Canvas**.

Show three distinct physics mechanics:
1. **Breath Glider (0:45 - 1:00)**: Show the "Crystal Caves" breath challenge. The user sustains a vowel into the mic. The Web Audio API reads the amplitude, converting it into wind force that pushes a glowing ember across the screen.
2. **Plosive Catapult (1:00 - 1:15)**: Switch to "The Shadow Market". The user speaks sharp consonants (P, B, T, K). The audio processor detects audio impulses (spikes in amplitude), firing a catapult to shatter silence barricades.
3. **Pitch Rollercoaster (1:15 - 1:25)**: Switch to "Mirror Valley". The user speaks with rising and falling intonation. The pitch tracking algorithm maps vocal frequency to the height of a rollercoaster track, visualizing prosody.

Toggle the **Agent Role Indicator** — labels show the Quest Agent narrating and the Coach Agent encouraging based on live physics scores.

**What judges will notice:**
> The rehabilitation exercises aren't hidden behind a clinical UI. They are the core gameplay loops, powered by real-time audio physics.

**Talking point:**
> "This isn't a mock-up. The Web Audio API is live-feeding amplitude and pitch data directly into a Matter.js physics engine. The user's breath literally becomes wind. Their plosives become kinetic impacts. This is visceral, visible rehabilitation."

---

### Minute 1:25 – 1:40 | Progress Dashboard — Memory Made Visible

**What to show:**
Navigate to the Progress Dashboard.

Display:
- XP bar: **1,240 XP → Level 4**
- Quest history: 23 quests completed, trend line showing improvement
- Speech accuracy chart: **72% → 78% → 84% → 88%** (live graph)
- Milestone badges earned: *"First Word Quest | 10 Sessions | The Speaking Shore"*
- Memory panel: What the system remembers — shown transparently to the user

**What judges will notice:**
> Progress is real, visible, and personal. The memory panel shows exactly what the AI knows — building trust.

**Talking point:**
> "The user can see their entire rehabilitation arc here. And they can see exactly what Foundry IQ has remembered. Transparency builds trust. Trust keeps users engaged."

---

### Minute 1:40 – 2:00 | Victory & Companion Reaction

**What to show:**
Complete a short quest challenge. Display the Victory Screen.

- Narrative victory text from Quest Agent: *"The Crystal Caves are yours, Voice Seeker. The shadow retreated before your words."*
- XP gained: +80, Physics Score: A+
- New world area unlocked: *"The Echoing Peaks — now accessible"*
- Coach Agent closing message: *"Three sessions ago, this quest felt impossible. Look at you now."*
- **Lumira (The Familiar)**: The companion sprite reacts to the high physics score, shifting from 'Cautious' to 'Joyful' and doing a celebratory animation.

**What judges will notice:**
> The experience closes with emotional resonance, real progress, and a reactive companion. The world acknowledged the user's effort in a way that feels earned.

**Talking point:**
> "The Coach Agent's final message was generated using session history. It knows what three sessions ago looked like. That is memory-driven rehabilitation design."

---

## Which Screen Creates the Strongest Impression

| Screen | Why It Lands |
|--------|-------------|
| **Home screen with memory loaded** | Instant differentiation — judges see Foundry IQ in 5 seconds |
| **Physics-driven Gameplay** | Shows the core innovation: turning clinical vocal exercises into visceral physics mechanics |
| **Agent chat with role indicators** | Multi-agent intelligence made visible and understandable |
| **Progress dashboard with memory panel** | Trust, transparency, and real rehabilitation data in one view |
| **Victory screen with Coach Agent recall** | Emotional resonance — the AI remembers. The user feels seen. |

---

## Demo Notes for Presenters

- **Start logged in** — never show the login screen during a timed demo
- **Have the memory dashboard pre-populated** with realistic data
- **Narrate the memory layer actively** — judges may not notice it unless you point to it
- **Use voice input live** if the environment permits — it is visually compelling
- **Show the Agent Role Indicator** — it is the clearest proof of multi-agent architecture
- **End on the Victory screen** — it is the most emotionally powerful moment in the flow

---

## Backup Demo Plan (If Live System Unavailable)

If the live system cannot be demoed:

1. Open the screenshot carousel in order: `01-home.png` → `02-quest-select.png` → `03-agent-chat.png` → `04-memory-progress.png` → `06-final-victory.png`
2. Narrate each screen using the talking points above
3. Play the demo video from `demo-video/demo-link.txt`
4. Emphasize the architecture diagram from `docs/architecture.md`

> The screenshots are designed to tell the full story even without a live system.
