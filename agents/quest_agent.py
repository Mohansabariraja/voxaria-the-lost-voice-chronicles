"""
Voxaria — Quest Agent
Narrative Driver: generates quest story, challenges, world-state text,
and physics_params that the frontend's Matter.js layer consumes.

Physics modes:
  - 'breath'    : mic amplitude → wind force (glider/ember)
  - 'plosive'   : amplitude spike → impulse catapult
  - 'pitch'     : pitch contour → rollercoaster spline
  - 'fluid'     : inhale/exhale → particle fluid sim (calm-down)
  - 'combined'  : all modes simultaneously (Act III bosses)
"""

from typing import Any, Dict, List, Optional
from .base_agent import BaseAgent


# ─── PHYSICS PARAMETER PROFILES ───────────────────────────────────────────────

PHYSICS_PROFILES: Dict[str, Dict[str, Any]] = {
    "breath": {
        "mode": "breath",
        "force_scale": 1.2,
        "target_duration_ms": 3000,
        "spawn_conditions": ["amplitude > 0.08"],
        "description": "Sustain vowels to move the ember across the screen",
        "ui_label": "🌬️ Breath Physics Active",
        "instruction": "Speak steadily — your breath carries the ember",
    },
    "breath-gentle": {
        "mode": "breath",
        "force_scale": 0.9,
        "target_duration_ms": 4000,
        "spawn_conditions": ["amplitude > 0.05"],
        "description": "Gentle sustained breath across the tides",
        "ui_label": "🌬️ Breath Physics Active",
        "instruction": "Let your breath carry the boat — steady wins",
    },
    "plosive": {
        "mode": "plosive",
        "force_scale": 1.5,
        "impulse_threshold": 0.65,
        "spawn_conditions": ["amplitude_delta > 0.4"],
        "description": "Sharp P, B, T, K sounds launch catapult projectiles",
        "ui_label": "💥 Plosive Impulse Active",
        "instruction": "Crisp consonants = bigger launch — P, B, T, K!",
    },
    "pitch": {
        "mode": "pitch",
        "force_scale": 1.0,
        "track_seed": 42,
        "sample_rate_ms": 80,
        "spawn_conditions": ["amplitude > 0.1"],
        "description": "Pitch contour builds rollercoaster track in real-time",
        "ui_label": "🎢 Pitch Rollercoaster Active",
        "instruction": "Vary your pitch — hear it become the track",
    },
    "fluid": {
        "mode": "fluid",
        "force_scale": 0.8,
        "particle_count": 120,
        "spawn_conditions": ["breath_rhythm_detected"],
        "description": "Inhale/exhale rhythm drives the particle fluid",
        "ui_label": "✨ Fluid Breath Sim Active",
        "instruction": "Breathe with the orb — inhale expands, exhale contracts",
    },
    "combined": {
        "mode": "combined",
        "force_scale": 1.3,
        "impulse_threshold": 0.6,
        "track_seed": 99,
        "particle_count": 80,
        "spawn_conditions": ["amplitude > 0.08", "amplitude_delta > 0.35"],
        "description": "All physics modes active — the Hush Throne's final challenge",
        "ui_label": "⚡ Combined Physics Active",
        "instruction": "Breath, pitch, and plosives — all at once. Face the Silence.",
    },
}


# ─── QUEST NARRATIVES + PHYSICS BINDING ───────────────────────────────────────

QUEST_DATA: Dict[str, Dict[str, Any]] = {
    "crystal-caves": {
        "act": 1,
        "title": "Crystal Caves",
        "icon": "🔮",
        "physics_profile": "breath",
        "physics_params": {
            **PHYSICS_PROFILES["breath"],
            "force_scale": 1.2,
            "target_duration_ms": 3000,
        },
        "opening": (
            "The Crystal Caves await, {hero}. Generations of silence have settled into these walls. "
            "Your voice — and only your voice — can illuminate what was lost. "
            "The first crystal dims before you. Breathe. Speak. Begin."
        ),
        "challenges": [
            "The first crystal dims. Speak the ancient phrase: "
            "'The light returns with every word spoken.' "
            "Watch your breath carry the ember across the cave.",
            "The cave echoes your voice back. Repeat after the Echo Keeper — "
            "'My voice is the key. My voice is the light.' "
            "Hold the final vowel as long as you can.",
            "The final crystal pulses with anticipation. Speak your own words — "
            "tell the caves why you have come on this journey. "
            "Let your full breath carry the story forward.",
        ],
        "challenge_complete": [
            "The crystal illuminates — your voice has power here, Seeker. "
            "Lumira's wings catch the light.",
            "The echo carries far. The cave remembers your voice now. "
            "Your breath score is growing.",
            "A wall of silence, shattered. Forward, Voice Keeper.",
        ],
        "victory": (
            "The Crystal Caves are yours, {hero}. Every crystal blazes with the memory of your voice. "
            "The darkness has retreated. The Echoing Peaks await those who prove themselves here — "
            "and today, you have proven yourself. Lumira blazes with golden light."
        ),
    },

    "whispering-shore": {
        "act": 1,
        "title": "Whispering Shore",
        "icon": "🌊",
        "physics_profile": "breath-gentle",
        "physics_params": {
            **PHYSICS_PROFILES["breath-gentle"],
        },
        "opening": (
            "The Whispering Shore stretches before you, {hero}. "
            "Salt air fills your lungs. Here, there is no hurry — only the steady rhythm of waves "
            "and the quiet courage of a voice rediscovering itself. "
            "The boat waits. Your breath is its wind."
        ),
        "challenges": [
            "The tide rolls in softly. Begin with a slow breath — speak: "
            "'The shore hears me. The waves carry my voice.' "
            "Let the sustained vowels push the boat forward.",
            "The gulls circle overhead. Call to them — "
            "'I am here. I am present. My voice finds its way.' "
            "Watch them respond to your breath's steadiness.",
            "The ocean is still. Share one thing you are proud of from your journey so far. "
            "Speak slowly, completely, letting your breath fill every pause.",
        ],
        "challenge_complete": [
            "The shore sighs with recognition — it has heard you.",
            "The gulls bank and wheel. Your voice reached them.",
            "The ocean holds your words gently. It will remember.",
        ],
        "victory": (
            "The Whispering Shore sings your name, {hero}. "
            "The waves will carry your voice to distant lands. "
            "Rest here a moment — then new horizons await."
        ),
    },

    "mirror-valley": {
        "act": 2,
        "title": "Mirror Valley",
        "icon": "🪞",
        "physics_profile": "pitch",
        "physics_params": {
            **PHYSICS_PROFILES["pitch"],
            "track_seed": 42,
        },
        "opening": (
            "Mirror Valley reflects everything — including the shape of your voice through time. "
            "The rollercoaster track appears as you speak, {hero}. "
            "Higher pitch builds rises. Flat affect builds flat, boring track. "
            "Make the coaster fly — make your voice soar."
        ),
        "challenges": [
            "Ask a question with rising intonation: "
            "'Are the mirrors listening to me?' "
            "Watch the rollercoaster track rise as your pitch climbs.",
            "Now say with falling certainty: "
            "'I know my voice. I trust my voice. It grows stronger each day.' "
            "Let the track descend with confidence.",
            "Tell a short story about your quest so far with as much emotional variation as you can. "
            "Make the coaster WILD. Make it fly.",
        ],
        "challenge_complete": [
            "The mirrors fracture — they cannot contain such shape and depth.",
            "Your pitch range increased by 4 semitones. The track reached its peak height!",
            "Mirror Valley yields. The coaster carries forward into the Shadow Market.",
        ],
        "victory": (
            "Mirror Valley shatters, {hero}. Your voice has form, depth, and music now. "
            "The Whisper Wraith recoils — flat voices cannot wound it, "
            "but yours rang with colour and life. The Shadow Market awaits."
        ),
    },

    "shadow-market": {
        "act": 2,
        "title": "The Shadow Market",
        "icon": "🏪",
        "physics_profile": "plosive",
        "physics_params": {
            **PHYSICS_PROFILES["plosive"],
            "impulse_threshold": 0.65,
        },
        "opening": (
            "The Shadow Market buzzes with whispers, {hero}, "
            "but the Hush has barricaded every stall with walls of silence. "
            "Sharp, crisp consonants shatter them — P, B, T, D, K, G. "
            "Each burst launches the catapult. Speak clearly. Strike hard."
        ),
        "challenges": [
            "Shatter the first wall. Say clearly, one at a time: "
            "'Pick. Pack. Tap. Kick. Break. Pound. Pop.' "
            "Feel each burst — the catapult fires with every plosive.",
            "Call to the merchants: "
            "'Buy! Sell! Trade! Tell me what you hold!' "
            "Strong plosives open the barricades. Watch the score climb.",
            "Make your final bid: speak a sentence with as many strong P and B sounds as you can. "
            "The catapult measures every burst. Launch them all.",
        ],
        "challenge_complete": [
            "The first wall SHATTERS. The catapult launches perfectly.",
            "Maximum plosive score on 'Pack' and 'Kick'! Your articulation is razor-sharp.",
            "The Shadow Market opens. The merchants remember you, {hero}.",
        ],
        "victory": (
            "The Shadow Market is yours, {hero}. "
            "The Hush retreats — your consonants cut through its barriers like light through dark. "
            "The Whisper Wraith waits in the Echoing Peaks. It will not survive your voice."
        ),
    },

    "echoing-peaks": {
        "act": 3,
        "title": "Echoing Peaks",
        "icon": "⛰️",
        "physics_profile": "combined",
        "physics_params": {
            **PHYSICS_PROFILES["combined"],
        },
        "opening": (
            "The Echoing Peaks stretch into a void of silence, {hero}. "
            "The Whisper Wraith waits at the summit — a ragdoll of stolen words held together "
            "by the Hush's chains. Only combined breath, pitch, and plosives can shatter it. "
            "This is everything you have learned. Use it all."
        ),
        "challenges": [
            "The Wraith manifests. Sustain a long vowel to push it back with wind force — "
            "then fire a sharp plosive to shatter one of its chains. Breath and burst, together.",
            "It screams in flat monotone. Counter with a fully varied sentence — "
            "make the pitch rollercoaster fly above the Wraith's level. "
            "Show it what a living voice sounds like.",
            "Final strike: speak your name with full breath, pitch variation, and a strong final consonant. "
            "Every system fires at once. Shatter the Whisper Wraith completely.",
        ],
        "challenge_complete": [
            "A chain breaks! The Wraith staggers. Lumira blazes — keep going!",
            "The Wraith recoils from your pitch's colour. It cannot match you.",
            "THE WRAITH SHATTERS. {hero} — you did it.",
        ],
        "victory": (
            "The Echoing Peaks ring with the sound of your victory, {hero}. "
            "The Whisper Wraith is no more — its stolen words return to the world, "
            "freed by your voice. The Hush Throne lies ahead. One final quest remains."
        ),
    },

    "hush-throne": {
        "act": 3,
        "title": "The Hush Throne — Final",
        "icon": "👑",
        "physics_profile": "combined",
        "physics_params": {
            **PHYSICS_PROFILES["combined"],
            "force_scale": 1.8,
            "impulse_threshold": 0.55,
        },
        "opening": (
            "You stand before the Hush Throne, {hero}. "
            "The Silence itself sits upon it — not a creature, but an absence. "
            "Every word you speak fills the void. Every breath is an act of reclamation. "
            "This is the final chronicle. Speak the Silence into nothing."
        ),
        "challenges": [
            "The Silence absorbs sound. Sustain the longest vowel you have ever spoken. "
            "Breath physics must carry the ember all the way across — no stopping. "
            "The Hush feeds on silence. Do not give it any.",
            "The Throne pulses with stolen intonation. Answer it: speak three sentences, "
            "each with different emotional colour — joy, resolve, and wonder. "
            "Make the rollercoaster shatter the Throne's walls.",
            "Speak the Words of Reclamation — your own words, your own story, "
            "in full voice, with full breath, with full feeling. "
            "This is the moment every quest has built toward. "
            "Speak, {hero}. The Chronicles end with your voice.",
        ],
        "challenge_complete": [
            "The Throne cracks. The void retreats. Your voice fills the space.",
            "The Silence writhes — it cannot withstand the shape of your intonation.",
            "THE HUSH THRONE SHATTERS. {hero} — the Chronicles are complete.",
        ],
        "victory": (
            "The Lost Voice Chronicles are complete, {hero}. "
            "The Hush Throne lies in fragments. Every word you ever lost has been reclaimed. "
            "Lumira blazes with light so bright she illuminates the entire realm. "
            "Your voice is restored. Your story continues — now in the world, not just in the quest. "
            "Every quest reclaimed a voice. And this time, it was yours."
        ),
    },
}


# ─── QUEST AGENT CLASS ────────────────────────────────────────────────────────

class QuestAgent(BaseAgent):
    """
    Quest Agent — Narrative Driver.

    Responsibilities:
    - Generate quest opening, challenge, and completion narratives
    - Emit physics_params for the frontend Matter.js layer
    - Track act progression and unlock Act II/III content
    - Adapt difficulty and pacing from memory context
    """

    name = "Quest Agent"
    role = "quest"
    AGENT_NAME = "Quest Agent"
    AGENT_ROLE = "quest"

    def get_opening(self, quest_id: str) -> Dict[str, Any]:
        """Return the opening narrative + physics params for a quest."""
        quest = QUEST_DATA.get(quest_id)
        if not quest:
            return {
                "type": "quest_opening",
                "agent": self.AGENT_ROLE,
                "text": "A new quest begins. Your voice lights the way.",
                "physics_params": PHYSICS_PROFILES["breath"],
            }

        hero_name = (self.memory_context or {}).get("hero_name", "Voice Keeper")
        text = quest["opening"].format(hero=hero_name)

        return {
            "type": "quest_opening",
            "agent": self.AGENT_ROLE,
            "quest_id": quest_id,
            "title": quest["title"],
            "icon": quest["icon"],
            "act": quest.get("act", 1),
            "text": text,
            "physics_params": quest["physics_params"],
            "physics_profile": quest.get("physics_profile", "breath"),
        }

    def get_challenge(self, quest_id: str, challenge_index: int) -> Dict[str, Any]:
        """Return challenge text + current physics params."""
        quest = QUEST_DATA.get(quest_id)
        if not quest:
            return {"type": "challenge", "agent": self.AGENT_ROLE, "text": "Speak your response.", "physics_params": None}

        challenges = quest.get("challenges", [])
        if challenge_index >= len(challenges):
            return {"type": "challenge_complete", "agent": self.AGENT_ROLE, "text": "Quest complete.", "physics_params": None}

        hero_name = (self.memory_context or {}).get("hero_name", "Voice Keeper")
        text = challenges[challenge_index].format(hero=hero_name)

        return {
            "type": "challenge",
            "agent": self.AGENT_ROLE,
            "quest_id": quest_id,
            "challenge_index": challenge_index,
            "challenge_total": len(challenges),
            "text": text,
            "physics_params": quest["physics_params"],
        }

    def get_challenge_complete(self, quest_id: str, challenge_index: int) -> Dict[str, Any]:
        """Return completion response for a challenge."""
        quest = QUEST_DATA.get(quest_id)
        if not quest:
            return {"type": "challenge_response", "agent": self.AGENT_ROLE, "text": "Well done, Voice Keeper."}

        responses = quest.get("challenge_complete", [])
        hero_name = (self.memory_context or {}).get("hero_name", "Voice Keeper")

        if challenge_index < len(responses):
            text = responses[challenge_index].format(hero=hero_name)
        else:
            text = f"Outstanding. Challenge {challenge_index + 1} complete."

        return {
            "type": "challenge_response",
            "agent": self.AGENT_ROLE,
            "text": text,
            "is_quest_complete": challenge_index >= len(quest.get("challenges", [])) - 1,
        }

    def get_victory(self, quest_id: str) -> Dict[str, Any]:
        """Return victory narrative."""
        quest = QUEST_DATA.get(quest_id)
        if not quest:
            return {"type": "victory", "agent": self.AGENT_ROLE, "text": "Quest complete. Your voice grows stronger."}

        hero_name = (self.memory_context or {}).get("hero_name", "Voice Keeper")
        text = quest["victory"].format(hero=hero_name)
        xp_reward = 150 if quest.get("act", 1) <= 1 else 200 if quest.get("act") == 2 else 350

        return {
            "type": "victory",
            "agent": self.AGENT_ROLE,
            "quest_id": quest_id,
            "text": text,
            "xp_reward": xp_reward,
            "act": quest.get("act", 1),
            "next_act_unlocked": quest.get("act", 1) < 3,
        }

    async def run(self, user_message: str, session_context: Dict[str, Any]) -> str:
        """
        Required by BaseAgent. Routes to respond() and returns plain text.
        """
        result = await self.respond(user_message, session_context)
        return result.get("text", "Your voice carries the quest forward.")

    async def respond(self, message: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Process a user message in the context of the current quest."""
        quest_id = (context or {}).get("quest_id", "crystal-caves")
        challenge_index = (context or {}).get("challenge_index", 0)
        physics_score = (context or {}).get("physics_score", 0)

        quest = QUEST_DATA.get(quest_id, {})
        hero_name = (self.memory_context or {}).get("hero_name", "Voice Keeper")

        response_text = quest.get("challenge_complete", [f"Your voice carries power, {hero_name}."])[
            min(challenge_index, len(quest.get("challenge_complete", [])) - 1)
        ].format(hero=hero_name)

        return {
            "type": "challenge_response",
            "agent": self.AGENT_ROLE,
            "text": response_text,
            "physics_params": quest.get("physics_params"),
            "physics_score": physics_score,
            "next_challenge": challenge_index + 1,
            "is_quest_complete": challenge_index >= len(quest.get("challenges", [])) - 1,
        }


def get_available_quests(completed_quests: List[str]) -> Dict[str, List[Dict[str, Any]]]:
    """
    Returns quests organized by act, with lock status based on completion.
    Act II unlocks after any Act I quest. Act III after any Act II quest.
    """
    act1_complete = any(
        QUEST_DATA.get(q, {}).get("act") == 1 for q in completed_quests
    )
    act2_complete = any(
        QUEST_DATA.get(q, {}).get("act") == 2 for q in completed_quests
    )

    result: Dict[str, List[Dict[str, Any]]] = {"act1": [], "act2": [], "act3": []}

    for quest_id, quest in QUEST_DATA.items():
        act = quest.get("act", 1)
        locked = (act == 2 and not act1_complete) or (act == 3 and not act2_complete)
        entry = {
            "id": quest_id,
            "title": quest["title"],
            "icon": quest["icon"],
            "act": act,
            "physics_mode": quest["physics_profile"],
            "physics_params": quest["physics_params"],
            "locked": locked,
            "completed": quest_id in completed_quests,
        }
        result[f"act{act}"].append(entry)

    return result
