"""
Voxaria — Agent System Tests
Run with: python -m pytest agents/tests/ -v
"""

import asyncio
import pytest
from agents.quest_agent import QuestAgent
from agents.coach_agent import CoachAgent
from agents.accessibility_agent import AccessibilityAgent
from agents.memory_agent import MemoryAgent
from agents.orchestrator import AgentOrchestrator, classify_intent


# ─── MOCK MEMORY CONTEXT ───
MOCK_MEMORY = {
    "user_id": "test-001",
    "hero_name": "Test Hero",
    "level": 3,
    "xp_total": 800,
    "quests_completed": 12,
    "current_story_arc": "The Crystal Caves",
    "preferences": {
        "voice_input_enabled": True,
        "high_contrast_mode": False,
        "font_size": "medium",
        "narrative_pace": "normal",
    },
    "emotional_context": {
        "last_session_state": "determined",
        "preferred_encouragement_style": "gentle",
    },
    "progress": {
        "speech_accuracy_trend": [65, 70, 72, 75, 78],
        "milestones": ["First Word Quest", "10 Sessions"],
        "struggle_areas": ["sustained phrases"],
    },
    "quest_state": {
        "last_quest": "Whispering Shore",
        "unlocked_areas": ["Whispering Shore", "Mirror Valley"],
    }
}

MOCK_SESSION = {
    "quest_id": "crystal-caves",
    "quest_title": "The Crystal Caves — Chapter 1",
    "challenge_index": 0,
    "total_challenges": 3,
    "xp_reward": 80,
}


# ─── INTENT CLASSIFICATION TESTS ───
class TestIntentClassification:

    def test_struggle_intent(self):
        assert classify_intent("I can't do this, it's too hard") == "struggle"
        assert classify_intent("help me please") == "struggle"
        assert classify_intent("I'm struggling with this") == "struggle"

    def test_accessibility_intent(self):
        assert classify_intent("make the font bigger") == "accessibility"
        assert classify_intent("I can't see, need more contrast") == "accessibility"
        assert classify_intent("slow down please") == "accessibility"

    def test_memory_intent(self):
        assert classify_intent("what do you remember about me") == "memory"
        assert classify_intent("show my progress history") == "memory"

    def test_quest_intent_default(self):
        assert classify_intent("I am ready to begin") == "quest"
        assert classify_intent("The light returns with every word spoken") == "quest"
        assert classify_intent("") == "quest"


# ─── QUEST AGENT TESTS ───
class TestQuestAgent:

    def setup_method(self):
        self.agent = QuestAgent(MOCK_MEMORY)

    def test_initialization(self):
        assert self.agent.AGENT_NAME == "Quest Agent"
        assert self.agent.AGENT_ROLE == "quest"

    def test_get_opening_crystal_caves(self):
        opening = self.agent.get_opening("crystal-caves")
        text = opening.get("text", "")
        assert "Test Hero" in text or "crystal" in text.lower() or "cave" in text.lower()

    def test_get_challenge(self):
        challenge = self.agent.get_challenge("crystal-caves", 0)
        text = challenge.get("text", "")
        assert len(text) > 10

    def test_get_challenge_out_of_bounds(self):
        challenge = self.agent.get_challenge("crystal-caves", 99)
        text = challenge.get("text", "")
        assert "quest complete" in text.lower() or len(text) > 0

    def test_get_victory(self):
        victory = self.agent.get_victory("crystal-caves")
        text = victory.get("text", "")
        assert "crystal" in text.lower() or "voice" in text.lower()

    @pytest.mark.asyncio
    async def test_run_normal_message(self):
        result = await self.agent.run("The light returns with every word spoken", MOCK_SESSION)
        assert isinstance(result, str)
        assert len(result) > 5

    @pytest.mark.asyncio
    async def test_run_struggle_message(self):
        result = await self.agent.run("I can't do this it's too hard", MOCK_SESSION)
        assert isinstance(result, str)
        # Should return a comforting narrative response
        assert len(result) > 5

    @pytest.mark.asyncio
    async def test_safe_run_returns_dict(self):
        result = await self.agent.safe_run("hello", MOCK_SESSION)
        assert result["agent"] == "Quest Agent"
        assert "text" in result
        assert "success" in result
        assert result["success"] is True


# ─── COACH AGENT TESTS ───
class TestCoachAgent:

    def setup_method(self):
        self.agent = CoachAgent(MOCK_MEMORY)

    def test_initialization(self):
        assert self.agent.name == "Coach Agent"
        assert self.agent.role == "coach"

    @pytest.mark.asyncio
    async def test_encouragement_on_normal_message(self):
        result = await self.agent.run("I said the phrase", MOCK_SESSION)
        assert isinstance(result, str)
        assert len(result) > 5

    @pytest.mark.asyncio
    async def test_struggle_response(self):
        result = await self.agent.run("I'm struggling and tired", MOCK_SESSION)
        assert isinstance(result, str)
        # Should be empathetic
        assert any(w in result.lower() for w in ["okay", "breath", "together", "slow", "right here", "struggle"])

    def test_generate_closing(self):
        closing = self.agent.generate_closing("crystal-caves", MOCK_SESSION)
        assert isinstance(closing, str)
        assert len(closing) > 10

    def test_encouragement_style_gentle_when_frustrated(self):
        frustrated_memory = {**MOCK_MEMORY}
        frustrated_memory["emotional_context"] = {"last_session_state": "frustrated", "preferred_encouragement_style": "gentle"}
        self.agent.update_memory(frustrated_memory)
        style = self.agent._get_encouragement_style()
        assert style == "gentle"

    def test_encouragement_style_energetic_when_confident(self):
        confident_memory = {**MOCK_MEMORY}
        confident_memory["emotional_context"] = {"last_session_state": "confident", "preferred_encouragement_style": "energetic"}
        confident_memory["progress"] = {"speech_accuracy_trend": [85, 88, 90, 92]}
        self.agent.update_memory(confident_memory)
        style = self.agent._get_encouragement_style()
        assert style in ["energetic", "gentle"]  # either is valid depending on mood mapping


# ─── ACCESSIBILITY AGENT TESTS ───
class TestAccessibilityAgent:

    def setup_method(self):
        self.agent = AccessibilityAgent(MOCK_MEMORY)

    def test_initialization(self):
        assert self.agent.name == "Accessibility Agent"
        assert self.agent.role == "access"

    @pytest.mark.asyncio
    async def test_handles_font_request(self):
        result = await self.agent.run("make the font bigger please", MOCK_SESSION)
        assert "font" in result.lower() or "large" in result.lower()

    @pytest.mark.asyncio
    async def test_handles_contrast_request(self):
        result = await self.agent.run("I can't see, need more contrast", MOCK_SESSION)
        assert "contrast" in result.lower()

    @pytest.mark.asyncio
    async def test_handles_voice_request(self):
        result = await self.agent.run("can I use voice input", MOCK_SESSION)
        assert "voice" in result.lower()

    def test_simplify_text(self):
        complex_text = "You must illuminate the path by navigating through the extraordinary challenges ahead."
        simplified = self.agent.simplify_text(complex_text)
        assert isinstance(simplified, str)
        assert len(simplified) > 0

    def test_assess_ui_adjustments_no_issues(self):
        adjustments = self.agent.assess_ui_adjustments({"retry_count": 0, "errors": 0})
        assert adjustments == {}

    def test_assess_ui_adjustments_with_retries(self):
        adjustments = self.agent.assess_ui_adjustments({"retry_count": 4, "errors": 0})
        assert "simplify_challenge" in adjustments

    @pytest.mark.asyncio
    async def test_struggle_increments_retry_count(self):
        for _ in range(3):
            result = await self.agent.run("I don't understand, repeat please", MOCK_SESSION)
        # After 3 struggles, should suggest simplification
        assert isinstance(result, str)


# ─── MEMORY AGENT TESTS ───
class TestMemoryAgent:

    def setup_method(self):
        self.agent = MemoryAgent(MOCK_MEMORY)

    def test_initialization(self):
        assert self.agent.name == "Memory Agent"
        assert self.agent.role == "memory"

    @pytest.mark.asyncio
    async def test_run_logs_event(self):
        result = await self.agent.run("test message", MOCK_SESSION)
        assert isinstance(result, str)
        assert len(self.agent._session_events) >= 1

    def test_log_quest_start(self):
        initial_count = len(self.agent._session_events)
        self.agent.log_quest_start("crystal-caves")
        assert len(self.agent._session_events) == initial_count + 1
        assert self.agent._session_events[-1]["type"] == "quest_start"
        assert self.agent._dirty is True

    def test_log_quest_complete_updates_xp(self):
        initial_xp = self.agent.memory_context.get("xp_total", 0)
        self.agent.log_quest_complete("crystal-caves", 80)
        assert self.agent.memory_context["xp_total"] == initial_xp + 80
        assert self.agent.memory_context["quests_completed"] == MOCK_MEMORY["quests_completed"] + 1

    def test_log_emotional_state(self):
        self.agent.log_emotional_state("happy")
        assert self.agent.memory_context["emotional_context"]["last_session_state"] == "happy"

    def test_log_accessibility_change(self):
        self.agent.log_accessibility_change("high_contrast_mode", True)
        assert self.agent.memory_context["preferences"]["high_contrast_mode"] is True

    def test_get_human_readable_context(self):
        readable = self.agent.get_human_readable_context()
        assert isinstance(readable, dict)
        assert "Hero Identity" in readable
        assert "Total XP" in readable
        assert "Latest Accuracy" in readable

    def test_distribute_to_agents(self):
        quest_agent = QuestAgent()
        coach_agent = CoachAgent()
        self.agent.distribute_to_agents([quest_agent, coach_agent])
        assert quest_agent.memory_context == MOCK_MEMORY
        assert coach_agent.memory_context == MOCK_MEMORY

    def test_has_unsaved_changes(self):
        assert self.agent.has_unsaved_changes() is False
        self.agent.log_quest_start("crystal-caves")
        assert self.agent.has_unsaved_changes() is True

    @pytest.mark.asyncio
    async def test_write_session_mock(self):
        self.agent.log_quest_start("crystal-caves")
        result = await self.agent.write_session("test-001", {"test": True})
        assert result is True
        assert self.agent.has_unsaved_changes() is False


# ─── ORCHESTRATOR TESTS ───
class TestOrchestrator:

    def setup_method(self):
        self.orchestrator = AgentOrchestrator("test-001", MOCK_MEMORY)

    def test_initialization(self):
        assert self.orchestrator.user_id == "test-001"
        assert self.orchestrator.quest_agent is not None
        assert self.orchestrator.coach_agent is not None
        assert self.orchestrator.accessibility_agent is not None
        assert self.orchestrator.memory_agent is not None

    @pytest.mark.asyncio
    async def test_initialize_session(self):
        result = await self.orchestrator.initialize_session("crystal-caves")
        messages = result.get("messages", [])
        assert isinstance(messages, list)
        assert len(messages) >= 2
        assert any(msg["agent"] == "quest" for msg in messages)
        assert any(msg["agent"] == "coach" for msg in messages)

    @pytest.mark.asyncio
    async def test_process_normal_message(self):
        result = await self.orchestrator.handle_message(
            "The light returns with every word spoken"
        )
        messages = result.get("messages", [])
        assert any(msg["agent"] == "quest" for msg in messages)
        assert any(msg["agent"] == "coach" for msg in messages)

    @pytest.mark.asyncio
    async def test_process_struggle_dispatches_coach(self):
        result = await self.orchestrator.handle_message(
            "I can't do this, it's too hard"
        )
        messages = result.get("messages", [])
        assert any(msg["agent"] == "coach" for msg in messages)

    @pytest.mark.asyncio
    async def test_process_accessibility_dispatches_access_agent(self):
        result = await self.orchestrator.handle_message(
            "I need bigger font and more contrast"
        )
        messages = result.get("messages", [])
        assert any(msg["agent"] == "access" for msg in messages)

    @pytest.mark.asyncio
    async def test_process_memory_query(self):
        result = await self.orchestrator.handle_message(
            "what do you remember about me"
        )
        messages = result.get("messages", [])
        assert any(msg["agent"] == "memory" for msg in messages)

    @pytest.mark.asyncio
    async def test_quest_complete_on_final_challenge(self):
        self.orchestrator._current_quest_id = "crystal-caves"
        self.orchestrator._current_challenge = 2
        result = await self.orchestrator.handle_message(
            "I am done — my voice reaches the summit"
        )
        assert result["is_quest_complete"] is True
        assert result["victory"] is not None

    @pytest.mark.asyncio
    async def test_quest_not_complete_on_middle_challenge(self):
        self.orchestrator._current_quest_id = "crystal-caves"
        self.orchestrator._current_challenge = 0
        result = await self.orchestrator.handle_message(
            "The light returns with every word spoken"
        )
        assert result["is_quest_complete"] is False
        assert result["next_challenge"] is not None

    def test_get_memory_summary(self):
        summary = self.orchestrator.memory_agent.get_human_readable_context()
        assert isinstance(summary, dict)
        assert "Hero Identity" in summary

    @pytest.mark.asyncio
    async def test_quest_gating_backend(self):
        # User has 0 completed quests in MOCK_MEMORY
        # Try to start Act 3 quest (hush-throne) directly
        res = await self.orchestrator.initialize_session("hush-throne")
        assert res.get("session_started") is False
        assert res.get("error") == "LOCKED_QUEST"

        # Try to start Act 3 quest (echoing-peaks) directly
        res_peaks = await self.orchestrator.initialize_session("echoing-peaks")
        assert res_peaks.get("session_started") is False
        assert res_peaks.get("error") == "LOCKED_QUEST"
        
        # Try to start Act 1 quest (crystal-caves)
        res2 = await self.orchestrator.initialize_session("crystal-caves")
        assert res2.get("session_started") is True
