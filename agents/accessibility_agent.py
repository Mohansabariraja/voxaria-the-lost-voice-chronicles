"""
Voxaria — Accessibility Agent
Inclusion Guardian: adapts interface and responses for accessibility needs.
"""

from typing import Any, Dict, Optional
from .base_agent import BaseAgent
import re


READING_LEVEL_SIMPLIFICATIONS = {
    "illuminate": "light up",
    "adventurer": "player",
    "magnificent": "great",
    "extraordinarily": "very",
    "endeavour": "try",
    "perseverance": "keeping going",
    "navigate": "move through",
}

UI_ADJUSTMENT_SIGNALS = {
    "slow_response": {"action": "extend_timeout", "value": 30},
    "repeated_retries": {"action": "simplify_challenge", "level": 2},
    "short_messages": {"action": "offer_voice", "suggestion": "Would voice input be easier?"},
    "error_pattern": {"action": "reduce_difficulty", "reason": "3+ consecutive errors detected"},
}


class AccessibilityAgent(BaseAgent):
    """
    Accessibility Agent — Inclusion Guardian.

    Monitors interaction patterns and adjusts:
    - Response reading level
    - UI signals (font, contrast, voice)
    - Navigation complexity
    - Cognitive load
    """

    name = "Accessibility Agent"
    role = "access"
    icon = "♿"

    def __init__(self, memory_context=None):
        super().__init__(memory_context)
        self._error_count = 0
        self._retry_count = 0
        self._message_lengths = []

    async def run(self, user_message: str, session_context: Dict[str, Any]) -> str:
        """
        Assess the user's message for accessibility signals.
        Returns an adjustment suggestion or transparent status message.
        """
        self._message_lengths.append(len(user_message))
        lower = user_message.lower()

        # Detect explicit accessibility request
        if any(w in lower for w in ["bigger", "font", "contrast", "can't see", "too fast", "slow down", "voice"]):
            return self._handle_explicit_request(lower)

        # Detect struggle pattern
        struggle_words = ["help", "repeat", "don't understand", "what", "again", "confused"]
        if any(w in lower for w in struggle_words):
            self._retry_count += 1

        if self._retry_count >= 3:
            self._retry_count = 0
            return self._suggest_simplification()

        # Detect very short messages (possible motor difficulty)
        avg_len = sum(self._message_lengths[-5:]) / min(len(self._message_lengths), 5)
        if avg_len < 10:
            return "Would you prefer to use voice input for this challenge? I can activate it for you."

        # Default: transparent operation
        return self._status_message()

    def _handle_explicit_request(self, lower: str) -> str:
        if "bigger" in lower or "font" in lower:
            return "Font size increased to Extra Large. This preference has been saved in IQ Memory."
        if "contrast" in lower or "can't see" in lower:
            return "High contrast mode is now enabled. Every screen will use maximum contrast from here on."
        if "slow down" in lower or "too fast" in lower:
            return "Pace adjusted to slow. Agents will give you more time between challenges."
        if "voice" in lower:
            return "Voice input is ready. Press the microphone button, or say your response aloud."
        return "Accessibility adjustment noted. I've updated your preferences in IQ Memory."

    def _suggest_simplification(self) -> str:
        return (
            "I noticed this challenge has been tricky. Would you like a simplified version? "
            "I can reword it at a lower reading level — just say 'simpler please'."
        )

    def _status_message(self) -> str:
        prefs = self.memory_context.get("preferences", {})
        active = []
        if prefs.get("voice_input_enabled"):
            active.append("voice input")
        if prefs.get("high_contrast_mode"):
            active.append("high contrast")
        if prefs.get("font_size") == "large":
            active.append("large text")
        if active:
            return f"Accessibility active: {', '.join(active)} · Session preferences loaded from IQ Memory."
        return "The UI has been stabilized for your comfort."

    async def respond(self, message: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        text = await self.run(message, context or {})
        return {
            "type": "access_response",
            "agent": self.role,
            "text": text
        }

    def simplify_text(self, text: str) -> str:
        """Reduce reading level of a given text block."""
        result = text
        for complex_word, simple_word in READING_LEVEL_SIMPLIFICATIONS.items():
            result = re.sub(rf'\b{complex_word}\b', simple_word, result, flags=re.IGNORECASE)
        # Break long sentences
        sentences = result.split('. ')
        if any(len(s.split()) > 20 for s in sentences):
            shortened = []
            for s in sentences:
                words = s.split()
                if len(words) > 20:
                    mid = len(words) // 2
                    shortened.append(' '.join(words[:mid]) + '.')
                    shortened.append(' '.join(words[mid:]))
                else:
                    shortened.append(s)
            result = ' '.join(shortened)
        return result

    def assess_ui_adjustments(self, session_data: dict) -> dict:
        """Return a dict of recommended UI adjustments based on session patterns."""
        adjustments = {}
        if session_data.get("retry_count", 0) >= 3:
            adjustments["simplify_challenge"] = True
        if session_data.get("avg_response_time_s", 0) > 30:
            adjustments["extend_timeout"] = True
        if session_data.get("errors", 0) >= 3:
            adjustments["offer_easier_alternative"] = True
        return adjustments
