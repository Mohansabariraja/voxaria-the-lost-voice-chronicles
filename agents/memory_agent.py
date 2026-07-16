"""
Voxaria — Memory Agent
Keeper of Stories: reads/writes Microsoft Foundry IQ memory.
Distributes context to all agents before each interaction.
"""

from typing import Any, Dict, List, Optional
from .base_agent import BaseAgent
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class MemoryAgent(BaseAgent):
    """
    Memory Agent — The Keeper of All Stories.

    Responsibilities:
    - Fetch user profile from Microsoft Foundry IQ at session start
    - Distribute memory context to all other agents
    - Write session events back to Foundry IQ after each interaction
    - Manage memory schema versioning
    - Handle privacy-aware memory operations
    """

    name = "Memory Agent"
    role = "memory"
    icon = "🧠"

    SCHEMA_VERSION = "1.2.0"

    def __init__(self, memory_context=None, foundry_iq_client=None):
        super().__init__(memory_context)
        self._foundry_client = foundry_iq_client  # Injected IQ API client
        self._session_events: List[Dict[str, Any]] = []
        self._dirty = False  # True if unsaved changes exist

    async def run(self, user_message: str, session_context: Dict[str, Any]) -> str:
        """Log this interaction and return a status message."""
        self._log_event("user_message", {
            "text": user_message[:200],  # Truncate for storage efficiency
            "challenge_index": session_context.get("challenge_index", 0),
            "quest_id": session_context.get("quest_id"),
            "timestamp": datetime.utcnow().isoformat()
        })
        hero = self._get_user_name()
        quests = self.memory_context.get("quests_completed", 0)
        return f"Session event logged · {hero} · Quest {quests + 1} in progress · IQ Memory active"

    async def respond(self, message: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        text = await self.run(message, context or {})
        return {
            "type": "memory_response",
            "agent": self.role,
            "text": text
        }

    # ─── FOUNDRY IQ OPERATIONS ───

    async def fetch_context(self, user_id: str) -> Dict[str, Any]:
        """
        Fetch the full memory context for a user from Microsoft Foundry IQ.
        Falls back to cached/mock data if IQ is unavailable.
        """
        if self._foundry_client:
            try:
                context = await self._foundry_client.get(user_id)
                logger.info(f"[Memory Agent] IQ context fetched for user {user_id}")
                self.memory_context = context
                return context
            except Exception as e:
                logger.warning(f"[Memory Agent] Foundry IQ unavailable: {e}. Using cached context.")

        # Return current in-memory context as fallback
        logger.info(f"[Memory Agent] Using local memory cache for user {user_id}")
        return self.memory_context

    async def write_session(self, user_id: str, session_delta: Dict[str, Any]) -> bool:
        """
        Write session delta (what changed this session) back to Foundry IQ.
        This is called asynchronously after each quest interaction.
        """
        delta = {
            "schema_version": self.SCHEMA_VERSION,
            "written_at": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "session_events": self._session_events,
            "updates": session_delta,
        }

        if self._foundry_client:
            try:
                await self._foundry_client.patch(user_id, delta)
                logger.info(f"[Memory Agent] Session written to IQ for user {user_id} — {len(self._session_events)} events")
                self._dirty = False
                self._session_events = []
                return True
            except Exception as e:
                logger.error(f"[Memory Agent] Failed to write to IQ: {e}")
                return False

        # Mock write — log locally
        logger.info(f"[Memory Agent] Mock IQ write: {len(self._session_events)} events for user {user_id}")
        self._dirty = False
        self._session_events = []
        return True

    # ─── CONTEXT DISTRIBUTION ───

    def distribute_to_agents(self, agents: list) -> None:
        """
        Share the current memory context with all other agents.
        Called by the orchestrator at session start and after each IQ fetch.
        """
        for agent in agents:
            agent.update_memory(self.memory_context)
        logger.debug(f"[Memory Agent] Context distributed to {len(agents)} agents")

    # ─── EVENT LOGGING ───

    def _log_event(self, event_type: str, data: Dict[str, Any]) -> None:
        """Log a session event to the in-memory buffer."""
        event = {
            "type": event_type,
            "data": data,
            "timestamp": datetime.utcnow().isoformat()
        }
        self._session_events.append(event)
        self._dirty = True

    def log_quest_start(self, quest_id: str) -> None:
        self._log_event("quest_start", {"quest_id": quest_id})

    def log_challenge_complete(self, quest_id: str, challenge_idx: int, accuracy: Optional[float] = None) -> None:
        self._log_event("challenge_complete", {
            "quest_id": quest_id,
            "challenge_index": challenge_idx,
            "accuracy": accuracy
        })

    def log_quest_complete(self, quest_id: str, xp_earned: int) -> None:
        self._log_event("quest_complete", {
            "quest_id": quest_id,
            "xp_earned": xp_earned,
            "completed_at": datetime.utcnow().isoformat()
        })
        # Update in-memory context (create copy to avoid mutating shared test dictionaries)
        self.memory_context = dict(self.memory_context)
        self.memory_context["quests_completed"] = self.memory_context.get("quests_completed", 0) + 1
        self.memory_context["xp_total"] = self.memory_context.get("xp_total", 0) + xp_earned
        if "completed_quests" not in self.memory_context:
            self.memory_context["completed_quests"] = []
        if quest_id not in self.memory_context["completed_quests"]:
            self.memory_context["completed_quests"].append(quest_id)

    def log_emotional_state(self, state: str) -> None:
        self._log_event("emotional_state", {"state": state})
        if "emotional_context" not in self.memory_context:
            self.memory_context["emotional_context"] = {}
        self.memory_context["emotional_context"]["last_session_state"] = state

    def log_accessibility_change(self, key: str, value: Any) -> None:
        self._log_event("accessibility_change", {"key": key, "value": value})
        if "preferences" not in self.memory_context:
            self.memory_context["preferences"] = {}
        self.memory_context["preferences"][key] = value

    # ─── MEMORY INSPECTION (for transparency UI) ───

    def get_human_readable_context(self) -> Dict[str, str]:
        """Return a plain-English version of stored memory for the user-facing memory panel."""
        ctx = self.memory_context
        prefs = ctx.get("preferences", {})
        emo = ctx.get("emotional_context", {})
        progress = ctx.get("progress", {})
        trend = progress.get("speech_accuracy_trend", [])

        return {
            "Hero Identity": f"{ctx.get('hero_name', 'Unknown')} · Level {ctx.get('level', 1)}",
            "Total XP": str(ctx.get("xp_total", 0)),
            "Quests Completed": str(ctx.get("quests_completed", 0)),
            "Current Story Arc": ctx.get("current_story_arc", "Not started"),
            "Last Session Mood": emo.get("last_session_state", "Unknown"),
            "Encouragement Style": emo.get("preferred_encouragement_style", "gentle"),
            "Preferred Pace": prefs.get("narrative_pace", "normal"),
            "Voice Input": "Enabled ✅" if prefs.get("voice_input_enabled") else "Disabled",
            "High Contrast": "Enabled ✅" if prefs.get("high_contrast_mode") else "Disabled",
            "Font Size": prefs.get("font_size", "medium").title(),
            "Latest Accuracy": f"{trend[-1]}%" if trend else "No data",
            "Accuracy Trend": f"{trend[0]}% → {trend[-1]}%" if len(trend) >= 2 else "Insufficient data",
            "Struggle Areas": ", ".join(progress.get("struggle_areas", [])) or "None noted",
            "Milestones Earned": str(len(progress.get("milestones", []))),
        }

    def has_unsaved_changes(self) -> bool:
        return self._dirty

    def __repr__(self):
        return f"<MemoryAgent events={len(self._session_events)} dirty={self._dirty}>"
