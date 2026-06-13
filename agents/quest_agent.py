"""
Voxaria — Quest Agent
Narrative Driver: generates quest story, challenges, and world-state text.
"""

from typing import Any, Dict
from .base_agent import BaseAgent


QUEST_NARRATIVES = {
    "crystal-caves": {
        "opening": (
            "The Crystal Caves await, {hero}. Generations of silence have settled into these walls. "
            "Your voice — and only your voice — can illuminate what was lost. "
            "The first crystal dims before you. The adventure begins."
        ),
        "challenges": [
            "The first crystal dims before you. Speak the ancient phrase: 'The light returns with every word spoken.'",
            "The cave echoes your voice back. Repeat after the Echo Keeper — 'My voice is the key. My voice is the light.'",
            "The final crystal pulses with anticipation. Speak your own words — tell the caves why you have come on this journey.",
        ],
        "challenge_complete": [
            "The crystal illuminates — your voice has power here, Seeker.",
            "The echo carries far. The cave remembers your voice now.",
            "A wall of silence, shattered. Forward, Voice Seeker.",
        ],
        "victory": (
            "The Crystal Caves are yours, {hero}. Every crystal blazes with the memory of your voice. "
            "The darkness has retreated. The Echoing Peaks await those who prove themselves here — "
            "and today, you have proven yourself."
        ),
    },
    "whispering-shore": {
        "opening": (
            "The Whispering Shore stretches before you, {hero}. "
            "Salt air fills your lungs. Here, there is no hurry — only the steady rhythm of waves "
            "and the quiet courage of a voice rediscovering itself."
        ),
        "challenges": [
            "The tide rolls in softly. Begin with a slow breath — speak: 'The shore hears me. The waves carry my voice.'",
            "The gulls circle overhead. Call to them — 'I am here. I am present. My voice finds its way.'",
            "The ocean is still. Share one thing you are proud of from your journey so far.",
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
        "opening": (
            "Mirror Valley glitters with reflected light, {hero}. "
            "Every sound you make here returns to you — amplified, transformed, made more beautiful. "
            "What you put in, you receive back threefold."
        ),
        "challenges": [
            "Your reflection appears in the valley mirror. Greet yourself — 'I see you. I am you. We speak as one.'",
            "The mirror ripples with each sound. Describe what you see in your reflection — speak for 10 seconds without stopping.",
            "The final reflection smiles back. Speak a message of encouragement to yourself — something you wish you'd heard at the start of this journey.",
        ],
        "challenge_complete": [
            "The mirror shimmers — it has accepted your voice.",
            "Your reflection speaks back. You are seen here.",
            "The valley holds your words in its walls forever.",
        ],
        "victory": (
            "The valley reflects your truth, {hero}. "
            "You have met yourself honestly today — and spoken. "
            "That is not a small thing. That is everything."
        ),
    },
    "silent-tower": {
        "opening": (
            "The Silent Tower, {hero}. You have been here before — and you conquered it. "
            "Return now not as a challenger, but as a champion. "
            "Sharpen what you have already mastered."
        ),
        "challenges": [
            "Stand at the tower gate. Say: 'I have returned to the Silent Tower, and I bring sound with me.'",
            "The stairs echo. Speak clearly as you climb: 'Each step is a word. Each word, a victory.'",
            "The pinnacle is near. Shout your hero name into the wind — let the world know the Voice Seeker has arrived.",
        ],
        "challenge_complete": [
            "The tower remembers your voice from before. It welcomes you back.",
            "Each step rings out. The silence retreats before you.",
            "Your name echoes from the summit. The world has heard.",
        ],
        "victory": (
            "The Silent Tower is silent no more, {hero}. "
            "You have returned and left it richer — filled with the sound of your continued progress. "
            "Every return is a new kind of victory."
        ),
    },
}

GENERIC_CHALLENGE_COMPLETE = [
    "The path forward illuminates. Your voice has been heard, {hero}.",
    "Another challenge answered. The world responds to your presence.",
    "Well spoken. The quest advances.",
]

STRUGGLE_RESPONSE = (
    "Even the bravest adventurers pause to gather their strength, {hero}. "
    "The {quest_title} is patient. When you are ready — the path remains open."
)


class QuestAgent(BaseAgent):
    """
    Quest Agent — Narrative Driver.
    Responsible for generating quest narratives, challenge prompts,
    world-state text, and story progression.
    """

    name = "Quest Agent"
    role = "quest"
    icon = "🗺️"

    def __init__(self, memory_context=None):
        super().__init__(memory_context)
        self._narrative_data = QUEST_NARRATIVES

    async def run(self, user_message: str, session_context: Dict[str, Any]) -> str:
        quest_id = session_context.get("quest_id", "crystal-caves")
        challenge_idx = session_context.get("challenge_index", 0)
        hero = self._get_user_name()
        lower = user_message.lower()

        narrative = self._narrative_data.get(quest_id, self._narrative_data["crystal-caves"])
        struggle_words = ["help", "hard", "can't", "difficult", "struggling", "don't understand", "repeat"]

        if any(w in lower for w in struggle_words):
            quest_title = session_context.get("quest_title", "quest")
            return STRUGGLE_RESPONSE.format(hero=hero, quest_title=quest_title)

        # Challenge complete — advance narrative
        complete_texts = narrative.get("challenge_complete", GENERIC_CHALLENGE_COMPLETE)
        idx = challenge_idx % len(complete_texts)
        return complete_texts[idx].format(hero=hero)

    def get_opening(self, quest_id: str) -> str:
        """Return the opening narrative for a quest."""
        hero = self._get_user_name()
        narrative = self._narrative_data.get(quest_id, self._narrative_data["crystal-caves"])
        return narrative["opening"].format(hero=hero)

    def get_challenge(self, quest_id: str, challenge_idx: int) -> str:
        """Return a specific challenge prompt."""
        narrative = self._narrative_data.get(quest_id, self._narrative_data["crystal-caves"])
        challenges = narrative.get("challenges", [])
        if challenge_idx < len(challenges):
            return challenges[challenge_idx]
        return "The quest continues — speak your truth."

    def get_victory(self, quest_id: str) -> str:
        """Return the quest victory narrative."""
        hero = self._get_user_name()
        narrative = self._narrative_data.get(quest_id, self._narrative_data["crystal-caves"])
        return narrative.get("victory", "You have completed the quest, {hero}. Well done.").format(hero=hero)
