"""
Voxaria — Base Agent Abstract Class
All agents inherit from this class.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
import logging
import time

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """
    Abstract base class for all Voxaria agents.

    Every agent has:
    - A unique name and role description
    - Access to shared memory context (from Foundry IQ)
    - An async run() method that processes user input and returns a response
    - Structured logging for every interaction
    - Error handling that returns a graceful fallback
    """

    name: str = "Base Agent"
    role: str = "Base Role"
    icon: str = "🤖"

    def __init__(self, memory_context: Optional[Dict[str, Any]] = None):
        self.memory_context = memory_context or {}
        self._interaction_count = 0
        logger.info(f"[{self.name}] Initialized with memory context: {bool(memory_context)}")

    def update_memory(self, context: Dict[str, Any]):
        """Update this agent's view of the shared memory context."""
        self.memory_context = context
        logger.debug(f"[{self.name}] Memory context updated")

    @abstractmethod
    async def run(self, user_message: str, session_context: Dict[str, Any]) -> str:
        """
        Process a user message and return an agent response.

        Args:
            user_message: The user's input text
            session_context: Current session state (quest, challenge index, etc.)

        Returns:
            A string response from this agent
        """
        pass

    async def safe_run(self, user_message: str, session_context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Wrapper around run() that adds:
        - Timing
        - Structured logging
        - Error handling with fallback response
        """
        start = time.time()
        self._interaction_count += 1
        try:
            response = await self.run(user_message, session_context)
            elapsed = time.time() - start
            logger.info(f"[{self.name}] Response generated in {elapsed:.2f}s (interaction #{self._interaction_count})")
            return {
                "agent": self.name,
                "role": self.role,
                "icon": self.icon,
                "text": response,
                "elapsed_ms": round(elapsed * 1000),
                "success": True
            }
        except Exception as e:
            elapsed = time.time() - start
            logger.error(f"[{self.name}] Error after {elapsed:.2f}s: {e}")
            return {
                "agent": self.name,
                "role": self.role,
                "icon": self.icon,
                "text": self._fallback_response(),
                "elapsed_ms": round(elapsed * 1000),
                "success": False,
                "error": str(e)
            }

    def _fallback_response(self) -> str:
        """Default fallback used when an error occurs."""
        return "I am still here with you. Let's take a moment and continue."

    def _get_user_name(self) -> str:
        return self.memory_context.get("hero_name", "Adventurer")

    def _get_accuracy(self) -> int:
        trend = self.memory_context.get("progress", {}).get("speech_accuracy_trend", [80])
        return trend[-1] if trend else 80

    def _get_mood(self) -> str:
        return self.memory_context.get("emotional_context", {}).get("last_session_state", "ready")

    def _get_pace(self) -> str:
        return self.memory_context.get("preferences", {}).get("narrative_pace", "normal")

    def __repr__(self):
        return f"<{self.name} interactions={self._interaction_count}>"
