"""
Voxaria — Agent Orchestrator
Routes user intent to the correct agents, runs them in parallel,
merges responses, triggers memory writes, and surfaces physics_params
to the frontend's Matter.js layer.

Physics flow:
  1. QuestAgent.get_opening()  →  includes physics_params
  2. Orchestrator merges physics_params into the session response
  3. Frontend reads physics_params from the /api/session/start response
  4. Matter.js layer initialises the correct physics engine mode
  5. On each /api/chat response, updated physics_score is echoed back
"""

import asyncio
import logging
from typing import Any, Dict, List, Optional

from .quest_agent import QuestAgent, get_available_quests
from .coach_agent import CoachAgent
from .accessibility_agent import AccessibilityAgent
from .memory_agent import MemoryAgent

logger = logging.getLogger(__name__)


# ─── INTENT CLASSIFICATION ─────────────────────────────────────────────────────

INTENT_PATTERNS = {
    "accessibility": [
        "bigger", "font", "contrast", "can't see", "too fast",
        "slow down", "voice input", "screen reader", "high contrast",
        "large text", "reduce motion",
    ],
    "struggle": [
        "help", "hard", "can't", "difficult", "struggling",
        "don't understand", "repeat", "again", "confused", "tired",
        "hurts", "can't speak", "voice won't",
    ],
    "memory": [
        "remember", "last time", "history", "progress",
        "what did i", "what have i", "how far", "my record",
    ],
    "physics_help": [
        "physics", "breath", "plosive", "pitch", "rollercoaster",
        "glider", "ember", "catapult", "fluid", "lumira", "familiar",
    ],
    "quest": [],  # default — everything else routes here
}


def classify_intent(message: str) -> str:
    lower = message.lower()
    for intent, keywords in INTENT_PATTERNS.items():
        if any(kw in lower for kw in keywords):
            return intent
    return "quest"


# ─── ORCHESTRATOR ─────────────────────────────────────────────────────────────

class AgentOrchestrator:
    """
    The Agent Orchestrator coordinates all four Voxaria agents.

    Responsibilities:
    1. Classify user intent
    2. Dispatch to appropriate agent(s) in parallel
    3. Merge responses into a single coherent output
    4. Surface physics_params from QuestAgent in every session response
    5. Trigger Memory Agent write after every interaction
    6. Track act progression and unlock state
    """

    def __init__(self, user_id: str, memory_context: Optional[Dict[str, Any]] = None):
        self.user_id = user_id
        self.memory_context = memory_context or {}

        # Initialise all agents
        self.memory_agent = MemoryAgent(memory_context)
        self.quest_agent = QuestAgent(memory_context)
        self.coach_agent = CoachAgent(memory_context)
        self.accessibility_agent = AccessibilityAgent(memory_context)

        self._all_agents = [
            self.quest_agent,
            self.coach_agent,
            self.accessibility_agent,
        ]

        # Session state
        self._current_quest_id: Optional[str] = None
        self._current_challenge: int = 0
        self._physics_score: int = 0
        self._lumira_mood: int = 0  # 0-100

        logger.info("[Orchestrator] Initialised for user %s", user_id)

    # ── Session start ──────────────────────────────────────────────────────────

    async def initialize_session(self, quest_id: str) -> Dict[str, Any]:
        """
        Prepare all agents for a new quest session.
        Returns opening messages + physics_params the frontend consumes.
        """
        self._current_quest_id = quest_id
        self._current_challenge = 0
        self._physics_score = 0

        # Fetch + distribute memory
        context = await self.memory_agent.fetch_context(self.user_id)
        self.memory_agent.distribute_to_agents(self._all_agents)

        # Enforce server-side quest gating
        completed = self.memory_agent.memory_context.get("completed_quests", [])
        available = get_available_quests(completed)
        is_locked = False
        for act, quests in available.items():
            for q in quests:
                if q["id"] == quest_id and q.get("locked"):
                    is_locked = True
        
        if is_locked:
            return {
                "session_started": False,
                "error": "LOCKED_QUEST",
                "message": f"Quest {quest_id} is locked. Complete previous acts first."
            }

        self.memory_agent.log_quest_start(quest_id)

        # Gather opening responses from quest + coach
        quest_opening = self.quest_agent.get_opening(quest_id)
        coach_msg = await self.coach_agent.get_session_opening(quest_id)

        # Memory context panel for frontend sidebar
        memory_panel = self.memory_agent.get_human_readable_context()

        # First challenge
        first_challenge = self.quest_agent.get_challenge(quest_id, 0)

        return {
            "session_started": True,
            "quest_id": quest_id,
            "physics_params": quest_opening.get("physics_params"),
            "physics_profile": quest_opening.get("physics_profile", "breath"),
            "messages": [
                quest_opening,
                coach_msg,
                {
                    "type": "memory_recall",
                    "agent": "memory",
                    "text": memory_panel.get("recall_text", "Your chronicle is restored."),
                    "panel": memory_panel,
                },
                first_challenge,
            ],
            "memory_context": memory_panel,
            "challenge_total": 3,
            "lumira_mood": self._lumira_mood,
        }

    # ── Chat turn ─────────────────────────────────────────────────────────────

    async def handle_message(
        self,
        message: str,
        physics_score: int = 0,
        amplitude: float = 0.0,
    ) -> Dict[str, Any]:
        """
        Process one user message turn. Returns merged agent responses.
        physics_score and amplitude are passed from the frontend mic input.
        """
        intent = classify_intent(message)
        self._physics_score = physics_score

        # Update Lumira mood based on interaction quality
        self._lumira_mood = min(100, self._lumira_mood + self._lumira_delta(physics_score, amplitude))

        context = {
            "quest_id": self._current_quest_id,
            "challenge_index": self._current_challenge,
            "physics_score": physics_score,
            "amplitude": amplitude,
            "lumira_mood": self._lumira_mood,
        }

        # Dispatch agents based on intent
        if intent == "struggle":
            responses = await asyncio.gather(
                self.quest_agent.respond(message, context),
                self.coach_agent.respond_to_struggle(message, context),
                self.accessibility_agent.respond(message, context),
            )
        elif intent == "accessibility":
            responses = await asyncio.gather(
                self.accessibility_agent.respond(message, context),
                self.coach_agent.respond(message, context),
            )
        elif intent == "memory":
            responses = await asyncio.gather(
                self.memory_agent.respond(message, context),
                self.quest_agent.respond(message, context),
            )
        elif intent == "physics_help":
            responses = [await self._physics_help_response()]
        else:
            # Default: quest + coach
            responses = await asyncio.gather(
                self.quest_agent.respond(message, context),
                self.coach_agent.respond(message, context),
            )

        # Advance challenge
        challenge_complete = self._current_challenge < 3
        self._current_challenge = min(3, self._current_challenge + 1)
        is_quest_complete = self._current_challenge >= 3

        # Fetch next challenge if not done
        next_challenge = None
        if not is_quest_complete:
            next_challenge = self.quest_agent.get_challenge(
                self._current_quest_id, self._current_challenge
            )

        # Victory if complete
        victory = None
        if is_quest_complete:
            victory = self.quest_agent.get_victory(self._current_quest_id)
            self.memory_agent.log_quest_complete(
                self._current_quest_id, victory.get("xp_reward", 100)
            )

        # Write memory
        await self.memory_agent.write_session(self.user_id, {
            "last_message": message,
            "challenge": self._current_challenge,
            "physics_score": physics_score,
            "lumira_mood": self._lumira_mood,
        })

        return {
            "messages": [r for r in responses if r],
            "next_challenge": next_challenge,
            "is_quest_complete": is_quest_complete,
            "victory": victory,
            "physics_params": (
                self.quest_agent.get_challenge(
                    self._current_quest_id, self._current_challenge
                ).get("physics_params") if not is_quest_complete else None
            ),
            "physics_score": self._physics_score,
            "lumira_mood": self._lumira_mood,
            "lumira_state": self._lumira_state_label(),
        }

    # ── Quest list ────────────────────────────────────────────────────────────

    def get_quest_list(self) -> Dict[str, Any]:
        """Return available quests organised by act with lock status."""
        completed = self.memory_context.get("completed_quests", [])
        return {
            "quests_by_act": get_available_quests(completed),
            "lumira_mood": self._lumira_mood,
        }

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _lumira_delta(self, physics_score: int, amplitude: float) -> int:
        """Calculate how much Lumira's mood improves per interaction."""
        delta = 5
        if physics_score > 50:
            delta += 8
        if amplitude > 0.3:
            delta += 5
        return delta

    def _lumira_state_label(self) -> str:
        if self._lumira_mood < 25:
            return "cautious"
        elif self._lumira_mood < 50:
            return "curious"
        elif self._lumira_mood < 75:
            return "joyful"
        return "radiant"

    async def _physics_help_response(self) -> Dict[str, Any]:
        return {
            "type": "physics_help",
            "agent": "quest",
            "text": (
                "The Voice Physics Engine translates your voice directly into force. "
                "🌬️ Breath sustain → wind that moves gliders. "
                "💥 Plosive bursts (P, B, T, K) → catapult impulses. "
                "🎢 Pitch variation → builds the rollercoaster track. "
                "✨ Steady breathing → controls the calm-down fluid sim. "
                "Lumira's mood reflects your overall performance across all systems."
            ),
            "physics_params": None,
        }
