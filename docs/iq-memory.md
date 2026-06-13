# Voxaria — Microsoft Foundry IQ Memory Integration

## Overview

Microsoft Foundry IQ memory is the **architectural spine of Voxaria**.

Without memory, Voxaria is just a quest game. With Foundry IQ memory, it becomes a **living rehabilitation companion** — one that knows who you are, where you've been, and where you need to go next.

This document describes what the memory layer stores, why it matters, how it changes the user experience over time, and how it is handled with appropriate privacy awareness.

---

## Why Memory Matters in Rehabilitation

Traditional rehabilitation tools have a fundamental flaw: **they forget**.

Each session begins from scratch. The AI has no sense of who you are, what you struggled with last Tuesday, or what finally clicked for you in your seventh session. Users must re-explain themselves. The system cannot personalize. Progress feels invisible.

**Foundry IQ memory eliminates this problem entirely.**

With persistent, structured memory, Voxaria:
- Recognizes returning users immediately
- Recalls what worked and what didn't
- Adjusts today's quest based on yesterday's performance
- Celebrates real milestones — not generic achievements
- Maintains emotional continuity across weeks and months of sessions

---

## What Voxaria Remembers

Memory is stored as structured JSON, versioned and schema-validated, in Microsoft Foundry IQ.

### Memory Schema

```json
{
  "user_id": "uuid",
  "display_name": "Mohan",
  "created_at": "2025-01-01T00:00:00Z",
  "last_session": "2025-06-12T14:30:00Z",

  "profile": {
    "hero_name": "The Voice Seeker",
    "level": 4,
    "xp_total": 1240,
    "quests_completed": 23,
    "current_story_arc": "The Crystal Caves"
  },

  "preferences": {
    "voice_input_enabled": true,
    "high_contrast_mode": true,
    "font_size": "large",
    "narrative_pace": "slow",
    "language": "en-IN",
    "reduced_motion": false
  },

  "emotional_context": {
    "last_session_state": "frustrated",
    "preferred_encouragement_style": "gentle",
    "avg_session_mood": "determined",
    "notes": "Responds well to narrative framing of achievements"
  },

  "progress": {
    "speech_accuracy_trend": [72, 78, 76, 84, 88],
    "best_quest_performance": "The Mirror Valley",
    "areas_of_struggle": ["sustained phrases", "rapid sequencing"],
    "milestones_reached": [
      "First Word Quest",
      "10 Session Badge",
      "The Speaking Shore"
    ]
  },

  "quest_state": {
    "last_quest": "The Silent Tower",
    "last_quest_outcome": "completed",
    "recommended_next": "The Crystal Caves — Chapter 1",
    "unlocked_areas": ["Whispering Shore", "Mirror Valley", "Silent Tower"]
  },

  "agent_decisions": {
    "coach_tone_history": ["energetic", "gentle", "gentle", "energetic"],
    "quest_difficulty_adjustments": [
      {"session": 15, "action": "difficulty_reduced", "reason": "3 consecutive struggles"}
    ]
  }
}
```

---

## Examples of Remembered Context

### Example 1: Returning User
> Memory recalls: last session ended in frustration. Preferred pace: slow.

**Without memory:** "Welcome! Choose a quest to begin."

**With Foundry IQ:** "Welcome back, Voice Seeker. Last time you walked the edge of the Silent Tower. Today, the Crystal Caves await — we'll start gently."

---

### Example 2: Adaptive Difficulty
> Memory recalls: 3 consecutive sessions with below-average completion rates.

**Without memory:** Quest Agent serves the same medium-difficulty quest again.

**With Foundry IQ:** Quest Agent automatically selects a shorter, easier quest variant. Coach Agent prepares an encouraging opening. The user never sees this decision — they simply experience a better-fit challenge.

---

### Example 3: Milestone Recognition
> Memory recalls: This is the user's 10th completed session.

**Without memory:** Session ends normally.

**With Foundry IQ:** Quest Agent delivers a special narrative milestone. Coach Agent delivers a genuine, personalized celebration. The user's profile updates to include the "10 Sessions — The Voice Returns" achievement. The world acknowledges their persistence.

---

### Example 4: Preference Recall
> Memory recalls: High contrast mode ON, voice input preferred, large font.

**Without memory:** Default interface loads. User must re-configure accessibility settings every session.

**With Foundry IQ:** Interface initializes immediately with all user preferences applied. The experience is ready before the user even touches the screen.

---

## How Memory Changes the Experience Over Time

Memory does not just make individual sessions better. It makes the entire journey richer.

| Timeline | Without Memory | With Foundry IQ Memory |
|----------|---------------|----------------------|
| **Session 1** | Generic welcome, default settings | Personalized onboarding, preferences set |
| **Session 5** | Same quests, no adaptation | Quests adjusted based on observed performance |
| **Session 10** | No milestone awareness | Narrative milestone celebrated in-world |
| **Session 20** | No change in coach tone | Coach tone adapted based on learned emotional pattern |
| **Month 3** | No long-arc narrative | Story arc advanced; new world areas unlocked based on journey |
| **After a gap** | Fresh start | "Welcome back. It's been 3 weeks. Here's where you left off." |

---

## Privacy-Aware Implementation

Voxaria's memory system is built with privacy as a design constraint, not an afterthought.

### Principles
| Principle | Implementation |
|-----------|---------------|
| **Minimum necessary data** | Only rehabilitation-relevant context is stored — no behavioral surveillance |
| **User transparency** | Users can view exactly what the system has stored about them at any time |
| **User control** | Users can delete specific memory entries or their entire profile on request |
| **Data residency** | Memory stored in user's selected geographic region (Foundry IQ regional config) |
| **No third-party sharing** | Memory data is never shared with advertising or analytics third parties |
| **Session separation** | Raw session logs are separate from long-term memory — only distilled insights persist |

### Consent Flow
1. On account creation, users are shown a plain-language summary of what is remembered
2. Users explicitly opt in to memory persistence
3. A "Memory Dashboard" in the UI shows all stored context in human-readable form
4. One-click "Reset My Memory" option available at all times

---

## Technical Integration Points

| Integration Point | Detail |
|-------------------|--------|
| **Session Start** | Memory Agent calls `foundry_iq.fetch(user_id)` — returns full context payload |
| **Agent Context Injection** | All agents receive memory payload before generating responses |
| **Session End** | Memory Agent calls `foundry_iq.write(user_id, session_delta)` — writes only what changed |
| **Async Writes** | Memory writes are non-blocking — handled via Celery background tasks |
| **Error Handling** | If Foundry IQ is unavailable, Redis cache provides last-known state gracefully |
| **Versioning** | Memory schema versioned — backward-compatible migrations on schema updates |
