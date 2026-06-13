from fastapi import FastAPI, HTTPException, Depends, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import json
import asyncio
import uuid
from datetime import datetime

app = FastAPI(
    title="Voxaria API",
    description="Multi-agent fantasy rehabilitation game backend — powered by Microsoft Foundry IQ",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── IN-MEMORY MOCK DATA (replace with Foundry IQ + PostgreSQL) ───
MOCK_USERS = {
    "user-001": {
        "user_id": "user-001",
        "display_name": "Mohan",
        "hero_name": "Voice Seeker",
        "level": 4,
        "xp_total": 1240,
        "quests_completed": 23,
        "current_story_arc": "The Crystal Caves",
        "preferences": {
            "voice_input_enabled": True,
            "high_contrast_mode": True,
            "font_size": "large",
            "narrative_pace": "slow",
            "language": "en-IN",
            "reduced_motion": False,
        },
        "emotional_context": {
            "last_session_state": "determined",
            "preferred_encouragement_style": "gentle",
            "avg_session_mood": "determined",
        },
        "progress": {
            "speech_accuracy_trend": [72, 75, 78, 76, 80, 82, 84, 85, 86, 88],
            "best_quest": "Mirror Valley",
            "struggle_areas": ["sustained phrases"],
            "milestones": ["First Word Quest", "10 Session Badge", "The Speaking Shore", "Silent Tower Champion"],
        },
        "quest_state": {
            "last_quest": "The Silent Tower",
            "last_quest_outcome": "completed",
            "recommended_next": "The Crystal Caves — Chapter 1",
            "unlocked_areas": ["Whispering Shore", "Mirror Valley", "Silent Tower"],
        },
        "last_session": "2026-06-10T14:30:00Z",
    }
}

QUESTS = {
    "crystal-caves": {
        "id": "crystal-caves",
        "title": "The Crystal Caves — Chapter 1",
        "description": "Darkness has gathered in the Crystal Caves. Only your voice can illuminate the path.",
        "difficulty": "medium",
        "xp_reward": 80,
        "duration_minutes": 8,
        "voice_friendly": True,
        "story_arc": "The Crystal Caves",
        "unlocked": True,
        "challenges": [
            "The first crystal dims before you. Speak the ancient phrase — 'The light returns with every word spoken.'",
            "The cave echoes your voice back. Repeat after the Echo Keeper — 'My voice is the key. My voice is the light.'",
            "The final crystal pulses. Speak your own words — tell the caves why you have come on this journey."
        ]
    },
    "whispering-shore": {
        "id": "whispering-shore",
        "title": "The Whispering Shore",
        "description": "A calm coastal challenge guided by the rhythm of waves.",
        "difficulty": "easy",
        "xp_reward": 40,
        "duration_minutes": 5,
        "voice_friendly": True,
        "story_arc": "The Shore Trilogy",
        "unlocked": True,
        "challenges": [
            "The tide rolls in softly. Begin — speak: 'The shore hears me. The waves carry my voice.'",
            "The gulls circle overhead. Call to them — 'I am here. I am present. My voice finds its way.'",
            "The ocean is still. Share one thing you are proud of from your journey so far."
        ]
    },
    "mirror-valley": {
        "id": "mirror-valley",
        "title": "Mirror Valley",
        "description": "In the valley of reflections, every word shapes the world around you.",
        "difficulty": "medium",
        "xp_reward": 60,
        "duration_minutes": 7,
        "voice_friendly": True,
        "story_arc": "The Mirror Path",
        "unlocked": True,
        "challenges": [
            "Your reflection appears. Greet yourself — 'I see you. I am you. We speak as one.'",
            "The mirror ripples with each sound. Describe what you see — speak for 10 seconds.",
            "Speak a message of encouragement to yourself — something you wish you had heard at the start."
        ]
    },
    "silent-tower": {
        "id": "silent-tower",
        "title": "The Silent Tower",
        "description": "Return to the conquered tower. Master what you have already won.",
        "difficulty": "easy",
        "xp_reward": 40,
        "duration_minutes": 6,
        "voice_friendly": True,
        "story_arc": "The Tower Saga",
        "unlocked": True,
        "completed": True,
        "challenges": [
            "Stand at the gate. Say: 'I have returned to the Silent Tower, and I bring sound with me.'",
            "The stairs echo. Speak clearly: 'Each step is a word. Each word, a victory.'",
            "Shout your hero name into the wind — let the world know the Voice Seeker has arrived."
        ]
    },
    "echoing-peaks": {
        "id": "echoing-peaks",
        "title": "The Echoing Peaks",
        "description": "A legendary challenge for those who have mastered the Crystal Caves.",
        "difficulty": "hard",
        "xp_reward": 120,
        "duration_minutes": 12,
        "voice_friendly": True,
        "story_arc": "The Peaks Ascent",
        "unlocked": False,
        "challenges": []
    }
}

ACTIVE_SESSIONS: Dict[str, dict] = {}

# ─── SCHEMAS ───
class QuestStartRequest(BaseModel):
    user_id: str
    quest_id: str

class QuestResponseRequest(BaseModel):
    session_id: str
    user_id: str
    user_message: str
    challenge_index: int

class MemoryUpdateRequest(BaseModel):
    user_id: str
    key: str
    value: Any

class AccessibilityPrefsRequest(BaseModel):
    user_id: str
    preferences: dict

# ─── ROUTES ───

@app.get("/")
async def root():
    return {
        "project": "Voxaria: The Lost Voice Chronicles",
        "version": "1.0.0",
        "tagline": "Every quest reclaims a voice.",
        "docs": "/docs"
    }

@app.get("/api/health")
async def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat(), "iq_memory": "connected"}

# ─── MEMORY / USER ───
@app.get("/api/users/{user_id}/memory")
async def get_user_memory(user_id: str):
    """Fetch full Foundry IQ memory context for a user."""
    user = MOCK_USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "status": "ok",
        "source": "foundry_iq",
        "data": user,
        "loaded_at": datetime.utcnow().isoformat()
    }

@app.patch("/api/users/{user_id}/memory")
async def update_user_memory(user_id: str, req: MemoryUpdateRequest):
    """Write a memory update back to Foundry IQ."""
    user = MOCK_USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # Nested key support
    keys = req.key.split(".")
    target = user
    for k in keys[:-1]:
        target = target.setdefault(k, {})
    target[keys[-1]] = req.value
    return {"status": "ok", "key": req.key, "written_to": "foundry_iq"}

@app.patch("/api/users/{user_id}/accessibility")
async def update_accessibility(user_id: str, req: AccessibilityPrefsRequest):
    """Update accessibility preferences in IQ memory."""
    user = MOCK_USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user["preferences"].update(req.preferences)
    return {"status": "ok", "preferences_saved": req.preferences, "memory": "foundry_iq"}

# ─── QUESTS ───
@app.get("/api/quests")
async def list_quests(user_id: Optional[str] = None):
    """List all quests, with AI recommendation if user_id provided."""
    quests_list = list(QUESTS.values())
    recommended = None
    if user_id and user_id in MOCK_USERS:
        # Simple recommendation: first unlocked, non-completed quest
        user = MOCK_USERS[user_id]
        recommended = user["quest_state"]["recommended_next"]
    return {
        "quests": quests_list,
        "recommended": recommended,
        "ai_reason": "Based on your last 3 sessions — your accuracy has improved 12%. You are ready for the next challenge.",
        "count": len(quests_list)
    }

@app.get("/api/quests/{quest_id}")
async def get_quest(quest_id: str):
    quest = QUESTS.get(quest_id)
    if not quest:
        raise HTTPException(status_code=404, detail="Quest not found")
    return quest

@app.post("/api/quests/start")
async def start_quest(req: QuestStartRequest):
    """Start a quest session. Returns session_id and opening agent messages."""
    quest = QUESTS.get(req.quest_id)
    if not quest:
        raise HTTPException(status_code=404, detail="Quest not found")
    if not quest.get("unlocked", False):
        raise HTTPException(status_code=403, detail="Quest is locked")

    session_id = str(uuid.uuid4())
    ACTIVE_SESSIONS[session_id] = {
        "session_id": session_id,
        "user_id": req.user_id,
        "quest_id": req.quest_id,
        "challenge_index": 0,
        "started_at": datetime.utcnow().isoformat(),
        "messages": []
    }

    # Generate opening agent responses
    user = MOCK_USERS.get(req.user_id, {})
    opening_messages = _generate_quest_opening(quest, user)

    return {
        "session_id": session_id,
        "quest": quest,
        "opening_messages": opening_messages,
        "first_challenge": quest["challenges"][0] if quest["challenges"] else None
    }

@app.post("/api/quests/respond")
async def quest_respond(req: QuestResponseRequest):
    """Process a user response during a quest. Returns multi-agent response."""
    session = ACTIVE_SESSIONS.get(req.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    quest = QUESTS.get(session["quest_id"])
    user = MOCK_USERS.get(req.user_id, {})

    # Log message
    session["messages"].append({
        "role": "user",
        "content": req.user_message,
        "timestamp": datetime.utcnow().isoformat()
    })

    # Generate multi-agent response
    responses = _generate_agent_response(req.user_message, req.challenge_index, quest, user)
    next_challenge = None
    quest_complete = False

    next_idx = req.challenge_index + 1
    if next_idx < len(quest["challenges"]):
        next_challenge = quest["challenges"][next_idx]
    else:
        quest_complete = True
        # Update user memory
        if req.user_id in MOCK_USERS:
            MOCK_USERS[req.user_id]["xp_total"] += quest["xp_reward"]
            MOCK_USERS[req.user_id]["quests_completed"] += 1

    return {
        "agent_responses": responses,
        "next_challenge": next_challenge,
        "challenge_index": next_idx,
        "quest_complete": quest_complete,
        "xp_earned": quest["xp_reward"] if quest_complete else 0,
        "memory_updated": True
    }

@app.get("/api/progress/{user_id}")
async def get_progress(user_id: str):
    """Get full progress data for progress dashboard."""
    user = MOCK_USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "user_id": user_id,
        "hero_name": user["hero_name"],
        "level": user["level"],
        "xp_total": user["xp_total"],
        "quests_completed": user["quests_completed"],
        "accuracy_trend": user["progress"]["speech_accuracy_trend"],
        "milestones": user["progress"]["milestones"],
        "current_arc": user["current_story_arc"],
        "unlocked_areas": user["quest_state"]["unlocked_areas"],
    }

# ─── AGENTS ENDPOINT ───
@app.post("/api/agents/recommend-quest")
async def recommend_quest(user_id: str):
    """AI-powered quest recommendation based on user memory."""
    user = MOCK_USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    trend = user["progress"]["speech_accuracy_trend"]
    latest = trend[-1] if trend else 0
    improving = len(trend) >= 2 and trend[-1] > trend[-2]
    if latest >= 80 and improving:
        recommended = "crystal-caves"
        reason = f"Your accuracy is {latest}% and improving. You're ready for this challenge."
    elif latest >= 60:
        recommended = "whispering-shore"
        reason = "A gentle session to build momentum before your next big challenge."
    else:
        recommended = "whispering-shore"
        reason = "Let's start with something comfortable and build from there."
    return {
        "recommended_quest_id": recommended,
        "quest": QUESTS.get(recommended),
        "reason": reason,
        "based_on": f"Last {len(trend)} sessions of IQ Memory",
        "agent": "Quest Agent + Memory Agent"
    }

# ─── WEBSOCKET for real-time agent streaming ───
@app.websocket("/ws/{session_id}")
async def websocket_agent_stream(ws: WebSocket, session_id: str):
    await ws.accept()
    try:
        while True:
            data = await ws.receive_json()
            msg_type = data.get("type")
            if msg_type == "user_message":
                # Simulate streaming agent responses
                responses = [
                    {"agent": "Quest Agent", "role": "quest", "delay": 0.5},
                    {"agent": "Coach Agent", "role": "coach", "delay": 1.5},
                ]
                for r in responses:
                    await asyncio.sleep(r["delay"])
                    await ws.send_json({
                        "type": "agent_response",
                        "agent": r["agent"],
                        "role": r["role"],
                        "text": f"[{r['agent']} responding to: {data.get('text','')}]",
                        "timestamp": datetime.utcnow().isoformat()
                    })
                # Memory agent final
                await asyncio.sleep(0.3)
                await ws.send_json({
                    "type": "memory_update",
                    "text": "Session event logged to IQ Memory",
                    "timestamp": datetime.utcnow().isoformat()
                })
            elif msg_type == "ping":
                await ws.send_json({"type": "pong"})
    except WebSocketDisconnect:
        pass

# ─── HELPER FUNCTIONS ───
def _generate_quest_opening(quest: dict, user: dict) -> list:
    hero = user.get("hero_name", "Adventurer")
    pace = user.get("preferences", {}).get("narrative_pace", "normal")
    mood = user.get("emotional_context", {}).get("last_session_state", "ready")
    opening = [
        {
            "agent": "Quest Agent",
            "role": "quest",
            "text": f"The {quest['title']} awaits, {hero}. The world has been waiting for your voice.",
            "style": "narrative"
        },
        {
            "agent": "Coach Agent",
            "role": "coach",
            "text": f"You've done {user.get('quests_completed', 0)} quests. Your accuracy has climbed. Trust what you've built.",
            "style": "motivational"
        },
        {
            "agent": "Memory Agent",
            "role": "memory",
            "text": f"IQ Memory loaded · Last mood: {mood} · Pace preference: {pace}",
            "style": "system"
        }
    ]
    return opening

def _generate_agent_response(user_msg: str, challenge_idx: int, quest: dict, user: dict) -> list:
    lower = user_msg.lower()
    struggle_words = ["help", "hard", "can't", "difficult", "struggling", "don't understand"]
    is_struggle = any(w in lower for w in struggle_words)
    hero = user.get("hero_name", "Adventurer")
    accuracy = user.get("progress", {}).get("speech_accuracy_trend", [80])
    latest_acc = accuracy[-1] if accuracy else 80

    responses = []
    if is_struggle:
        responses.append({
            "agent": "Coach Agent", "role": "coach",
            "text": "That's completely okay. Take a breath — we will try this together at your pace. The cave is patient.",
            "style": "motivational"
        })
        responses.append({
            "agent": "Quest Agent", "role": "quest",
            "text": f"Even the bravest adventurers pause, {hero}. The crystal will wait for your voice.",
            "style": "narrative"
        })
        responses.append({
            "agent": "Accessibility Agent", "role": "access",
            "text": "Would you prefer a simplified version of this challenge? I can adjust the language level.",
            "style": "system"
        })
    else:
        coach_msgs = [
            "Beautifully done. The world heard you.",
            f"Your accuracy is at {latest_acc}% and climbing. This is what progress sounds like.",
            "That response showed real strength. Keep going.",
            f"Extraordinary, {hero}. The {quest['title']} acknowledges your voice.",
        ]
        responses.append({
            "agent": "Quest Agent", "role": "quest",
            "text": f"The {quest['title']} responds to your voice. The path forward illuminates.",
            "style": "narrative"
        })
        responses.append({
            "agent": "Coach Agent", "role": "coach",
            "text": coach_msgs[challenge_idx % len(coach_msgs)],
            "style": "motivational"
        })
        responses.append({
            "agent": "Memory Agent", "role": "memory",
            "text": "Challenge response logged · Accuracy data updated in IQ Memory",
            "style": "system"
        })
    return responses


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
