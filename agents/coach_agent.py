"""
Voxaria — Coach Agent
Motivational Guide: provides encouragement, detects struggle, celebrates milestones.
"""

from typing import Any, Dict, Optional
from .base_agent import BaseAgent


ENCOURAGEMENT_BANK = {
    "gentle": [
        "That was genuinely good. Take a breath — you're doing this.",
        "I noticed that. Every word you speak is real progress. Keep going.",
        "You're moving forward. That's all that matters right now.",
        "There's no rush here. What you just did — that matters.",
        "The Flame Keeper sees your effort. It is enough. It is more than enough.",
    ],
    "energetic": [
        "That's the voice I knew was in there! Keep going — this is your moment.",
        "Incredible! Your accuracy is climbing. The world is listening.",
        "YES. That's exactly what we've been building toward. Feel that.",
        "You are ON FIRE today, Voice Seeker. Don't hold back now.",
        "That was extraordinary. The crystals glow brighter with every word.",
    ],
    "celebratory": [
        "MILESTONE! Look at what you've achieved. That deserves a moment.",
        "Do you remember where you started? Look at you now. This is transformation.",
        "Three sessions ago, this felt impossible. Today you did it. Let that land.",
        "This is what 23 quests of hard work looks like. You've earned every XP.",
        "The world of Voxaria remembers this moment. So will you.",
    ],
}

STRUGGLE_RESPONSES = [
    "I noticed that was harder than expected. That's completely okay. Take a breath — we'll try again together.",
    "Struggle is not failure. It's the exact moment before improvement. I've seen this before.",
    "Let's slow down. You don't have to rush through this. The quest will wait.",
    "Every great adventurer has moments like this. It doesn't define your journey. Your persistence does.",
    "I'm right here. Take your time. When you're ready, we'll go again — and this time, I think it'll click.",
]

MILESTONE_MESSAGES = {
    10: "Ten sessions. Ten moments of showing up. That is not nothing — that is everything.",
    25: "Twenty-five quests completed. A quarter century of voice, reclaimed one session at a time.",
    50: "Fifty quests. You have built something remarkable here. The world of Voxaria will not forget this.",
}


class CoachAgent(BaseAgent):
    """
    Coach Agent — Motivational Guide.
    Detects emotional state, selects encouragement style,
    generates personalized motivation, celebrates milestones.
    """

    name = "Coach Agent"
    role = "coach"
    icon = "💪"

    def __init__(self, memory_context=None):
        super().__init__(memory_context)
        self._response_counter = 0

    async def run(self, user_message: str, session_context: Dict[str, Any]) -> str:
        lower = user_message.lower()
        struggle_words = ["help", "hard", "can't", "difficult", "struggling", "don't understand", "tired", "quit"]
        is_struggle = any(w in lower for w in struggle_words)

        if is_struggle:
            return self._struggle_response()

        # Check for milestone
        quest_count = self.memory_context.get("quests_completed", 0)
        milestone_msg = MILESTONE_MESSAGES.get(quest_count)
        if milestone_msg:
            return milestone_msg

        return self._encouragement()

    async def get_session_opening(self, quest_id: str) -> Dict[str, Any]:
        """Return the opening message for a new session."""
        return {
            "type": "coach_opening",
            "agent": self.role,
            "text": "I'm right here with you. Let's find your voice."
        }

    async def respond_to_struggle(self, message: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Return a specific response for struggle intent."""
        return {
            "type": "coach_response",
            "agent": self.role,
            "text": self._struggle_response()
        }

    async def respond(self, message: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Process message and return structured response."""
        text = await self.run(message, context or {})
        return {
            "type": "coach_response",
            "agent": self.role,
            "text": text
        }

    def _encouragement(self) -> str:
        style = self._get_encouragement_style()
        bank = ENCOURAGEMENT_BANK.get(style, ENCOURAGEMENT_BANK["gentle"])
        msg = bank[self._response_counter % len(bank)]
        self._response_counter += 1
        return msg

    def _struggle_response(self) -> str:
        msgs = STRUGGLE_RESPONSES
        msg = msgs[self._response_counter % len(msgs)]
        self._response_counter += 1
        return msg

    def _get_encouragement_style(self) -> str:
        """
        Determine coaching style from memory context.
        Defaults to gentle if uncertain.
        """
        preferred = self.memory_context.get("emotional_context", {}).get(
            "preferred_encouragement_style", "gentle"
        )
        accuracy = self._get_accuracy()
        mood = self._get_mood()

        if mood in ["excited", "energetic", "confident"] and accuracy >= 85:
            return "energetic"
        if mood in ["frustrated", "tired", "struggling"]:
            return "gentle"
        return preferred

    def generate_closing(self, quest_id: str, session_data: dict) -> str:
        """Generate a personalized session-closing message using memory."""
        hero = self._get_user_name()
        accuracy = self._get_accuracy()
        quests = self.memory_context.get("quests_completed", 0)
        trend = self.memory_context.get("progress", {}).get("speech_accuracy_trend", [80, 88])

        # Calculate improvement
        if len(trend) >= 2:
            improvement = trend[-1] - trend[0]
            return (
                f"'{improvement} percentage points of accuracy gained since Session 1. "
                f"That's not luck — that's {quests} quests of real work, {hero}. "
                f"The Flame Keeper will remember this session.'"
            )
        return (
            f"'You showed up today, {hero}. In the long arc of this journey, "
            f"that will matter more than you know.'"
        )
