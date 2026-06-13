"""
Voxaria — Agent Orchestrator
Routes user intent to the correct agents, runs them in parallel,
merges responses, and triggers memory writes.
"""

import asyncio
from typing import Any, Dict, List, Optional
import logging

from .quest_agent import QuestAgent
from .coach_agent import CoachAgent
from .accessibility_agent import AccessibilityAgent
from .memory_agent import MemoryAgent

logger = logging.getLogger(__name__)


# ─── INTENT CLASSIFICATION ───
INTENT_PATTERNS = {
    "struggle": ["help", "hard", "can't", "difficult", "struggling", "don't understand", "repeat", "again", "confused", "tired"],
    "accessibility": ["bigger", "font", "contrast", "can't see", "too fast", "slow down", "voice input", "screen reader"],
    "memory": ["remember", "last time", "history", "progress", "what did i", "what have i"],
    "quest": [],  # default — everything else goes to quest
}


def classify_intent(message: str) -> str:
    lower = message.lower()
    for intent, keywords in INTENT_PATTERNS.items():
        if any(kw in lower for kw in keywords):
            return intent
    return "quest"


class AgentOrchestrator:
    """
    The Agent Orchestrator coordinates all four Voxaria agents.

    Responsibilities:
    1. Classify user intent
    2. Dispatch to the appropriate agent(s)
    3. Support parallel agent execution (asyncio.gather)
    4. Merge responses into a single coherent output
    5. Trigger Memory Agent write after every interaction
    """

    def __init__(self, user_id: str, memory_context: Optional[Dict[str, Any]] = None):
        self.user_id = user_id

        # Initialize agents
        self.memory_agent = MemoryAgent(memory_context)
        self.quest_agent = QuestAgent(memory_context)
        self.coach_agent = CoachAgent(memory_context)
        self.accessibility_agent = AccessibilityAgent(memory_context)

        self._all_agents = [
            self.quest_agent,
            self.coach_agent,
            self.accessibility_agent,
        ]

        logger.info(f"[Orchestrator] Initialized for user {user_id}")

    async def initialize_session(self, quest_id: str) -> List[Dict[str, Any]]:
        """
        Prepare all agents for a new quest session.
        Fetches memory, distributes to agents, returns opening messages.
        """
        # Fetch memory (in production: from Foundry IQ)
        context = await self.memory_agent.fetch_context(self.user_id)
        self.memory_agent.distribute_to_agents(self._all_agents)
        self.memory_agent.log_quest_start(quest_id)

        # Build opening messages from Quest + Coach + Memory agents
        quest_opening = self.quest_agent.get_opening(quest_id)
        coach_msg = await self.coach_agent.safe_run("session_start", {"quest_id": quest_id, "type": "opening"})

        messages = [
            {
                "agent": "Quest Agent",
                "role": "quest",
                "icon": "🗺️",
                "text": quest_opening,
                "style": "narrative",
                "source": "quest_agent"
            },
            {
                "agent": "Coach Agent",
                "role": "coach",
                "icon": "💪",
                "text": coach_msg["text"],
                "style": "motivational",
                "source": "coach_agent"
            },
            {
                "agent": "Memory Agent",
                "role": "memory",
                "icon": "🧠",
                "text": f"IQ Memory loaded · {self.memory_agent._get_user_name()} · Last mood: {self.memory_agent._get_mood()} · Pace: {self.memory_agent._get_pace()}",
                "style": "system",
                "source": "memory_agent"
            }
        ]
        return messages

    async def process(
        self,
        user_message: str,
        session_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Main orchestration method. Processes a user message through all relevant agents.

        Returns:
        {
            "intent": str,
            "agent_responses": [...],
            "primary_response": str,
            "next_challenge": str | None,
            "quest_complete": bool,
            "xp_earned": int
        }
        """
        intent = classify_intent(user_message)
        logger.info(f"[Orchestrator] Intent classified as: {intent}")

        challenge_idx = session_context.get("challenge_index", 0)
        quest_id = session_context.get("quest_id", "crystal-caves")

        # ─── SELECT AGENTS BASED ON INTENT ───
        if intent == "struggle":
            agent_tasks = [
                self.coach_agent.safe_run(user_message, session_context),
                self.quest_agent.safe_run(user_message, session_context),
                self.accessibility_agent.safe_run(user_message, session_context),
                self.memory_agent.safe_run(user_message, session_context),
            ]
        elif intent == "accessibility":
            agent_tasks = [
                self.accessibility_agent.safe_run(user_message, session_context),
                self.coach_agent.safe_run(user_message, session_context),
                self.memory_agent.safe_run(user_message, session_context),
            ]
        elif intent == "memory":
            human_ctx = self.memory_agent.get_human_readable_context()
            summary = " · ".join(f"{k}: {v}" for k, v in list(human_ctx.items())[:5])
            return {
                "intent": intent,
                "agent_responses": [{
                    "agent": "Memory Agent", "role": "memory", "icon": "🧠",
                    "text": f"Here is what I remember about your journey: {summary}",
                    "style": "system"
                }],
                "primary_response": summary,
                "next_challenge": None,
                "quest_complete": False,
                "xp_earned": 0
            }
        else:
            # Standard quest interaction — Quest + Coach + Memory
            agent_tasks = [
                self.quest_agent.safe_run(user_message, session_context),
                self.coach_agent.safe_run(user_message, session_context),
                self.memory_agent.safe_run(user_message, session_context),
            ]

        # ─── PARALLEL AGENT EXECUTION ───
        agent_results = await asyncio.gather(*agent_tasks, return_exceptions=True)
        agent_responses = []
        for result in agent_results:
            if isinstance(result, Exception):
                logger.error(f"[Orchestrator] Agent error: {result}")
                continue
            agent_responses.append({
                "agent": result["agent"],
                "role": result["role"],
                "icon": result["icon"],
                "text": result["text"],
                "style": self._role_to_style(result["role"])
            })

        # ─── DETERMINE QUEST STATE ───
        quest_challenges = session_context.get("total_challenges", 3)
        next_challenge_idx = challenge_idx + 1
        quest_complete = next_challenge_idx >= quest_challenges

        next_challenge = None
        if not quest_complete:
            next_challenge = self.quest_agent.get_challenge(quest_id, next_challenge_idx)

        xp_earned = 0
        if quest_complete:
            xp_reward = session_context.get("xp_reward", 80)
            xp_earned = xp_reward
            self.memory_agent.log_quest_complete(quest_id, xp_earned)
            # Add victory messages
            agent_responses.append({
                "agent": "Quest Agent", "role": "quest", "icon": "🗺️",
                "text": self.quest_agent.get_victory(quest_id),
                "style": "narrative"
            })
            closing = self.coach_agent.generate_closing(quest_id, session_context)
            agent_responses.append({
                "agent": "Coach Agent", "role": "coach", "icon": "💪",
                "text": closing, "style": "motivational"
            })
        else:
            self.memory_agent.log_challenge_complete(quest_id, challenge_idx)

        # ─── ASYNC MEMORY WRITE (non-blocking) ───
        asyncio.create_task(
            self.memory_agent.write_session(self.user_id, {
                "last_quest": quest_id,
                "challenge_progress": next_challenge_idx,
                "quest_complete": quest_complete,
                "xp_earned": xp_earned,
            })
        )

        primary = next(
            (r["text"] for r in agent_responses if r["role"] == "quest"),
            agent_responses[0]["text"] if agent_responses else "Continue your journey."
        )

        return {
            "intent": intent,
            "agent_responses": agent_responses,
            "primary_response": primary,
            "next_challenge": next_challenge,
            "next_challenge_index": next_challenge_idx,
            "quest_complete": quest_complete,
            "xp_earned": xp_earned,
            "memory_saved": True
        }

    def _role_to_style(self, role: str) -> str:
        styles = {
            "quest": "narrative",
            "coach": "motivational",
            "access": "system",
            "memory": "system"
        }
        return styles.get(role, "default")

    def get_memory_summary(self) -> Dict[str, str]:
        """Return human-readable memory context for the UI memory panel."""
        return self.memory_agent.get_human_readable_context()

    def __repr__(self):
        return f"<AgentOrchestrator user={self.user_id}>"
