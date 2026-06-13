"""
Voxaria — Backend API Tests
Run with: pytest backend/tests/ -v
"""

import pytest
from fastapi.testclient import TestClient
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import app

client = TestClient(app)


# ─── ROOT & HEALTH ───
class TestHealthRoutes:

    def test_root(self):
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["project"] == "Voxaria: The Lost Voice Chronicles"
        assert "version" in data

    def test_health(self):
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "iq_memory" in data


# ─── USER MEMORY ───
class TestMemoryRoutes:

    def test_get_user_memory_success(self):
        response = client.get("/api/users/user-001/memory")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["source"] == "foundry_iq"
        assert "data" in data
        assert data["data"]["user_id"] == "user-001"

    def test_get_user_memory_not_found(self):
        response = client.get("/api/users/nonexistent-user/memory")
        assert response.status_code == 404

    def test_patch_user_memory(self):
        response = client.patch("/api/users/user-001/memory", json={
            "user_id": "user-001",
            "key": "emotional_context.last_session_state",
            "value": "happy"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"

    def test_update_accessibility_prefs(self):
        response = client.patch("/api/users/user-001/accessibility", json={
            "user_id": "user-001",
            "preferences": {
                "high_contrast_mode": True,
                "font_size": "extra-large"
            }
        })
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "high_contrast_mode" in data["preferences_saved"]


# ─── QUESTS ───
class TestQuestRoutes:

    def test_list_quests(self):
        response = client.get("/api/quests")
        assert response.status_code == 200
        data = response.json()
        assert "quests" in data
        assert len(data["quests"]) > 0
        assert "count" in data

    def test_list_quests_with_recommendation(self):
        response = client.get("/api/quests?user_id=user-001")
        assert response.status_code == 200
        data = response.json()
        assert "recommended" in data
        assert data["recommended"] is not None

    def test_get_quest_success(self):
        response = client.get("/api/quests/crystal-caves")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == "crystal-caves"
        assert "title" in data
        assert "challenges" in data

    def test_get_quest_not_found(self):
        response = client.get("/api/quests/nonexistent-quest")
        assert response.status_code == 404

    def test_start_quest_success(self):
        response = client.post("/api/quests/start", json={
            "user_id": "user-001",
            "quest_id": "crystal-caves"
        })
        assert response.status_code == 200
        data = response.json()
        assert "session_id" in data
        assert "opening_messages" in data
        assert len(data["opening_messages"]) > 0
        assert "first_challenge" in data

    def test_start_quest_locked(self):
        response = client.post("/api/quests/start", json={
            "user_id": "user-001",
            "quest_id": "echoing-peaks"
        })
        assert response.status_code == 403

    def test_start_quest_not_found(self):
        response = client.post("/api/quests/start", json={
            "user_id": "user-001",
            "quest_id": "nonexistent"
        })
        assert response.status_code == 404

    def test_quest_respond(self):
        # First start a quest to get a session_id
        start_response = client.post("/api/quests/start", json={
            "user_id": "user-001",
            "quest_id": "whispering-shore"
        })
        session_id = start_response.json()["session_id"]

        # Now respond
        response = client.post("/api/quests/respond", json={
            "session_id": session_id,
            "user_id": "user-001",
            "user_message": "The shore hears me. The waves carry my voice.",
            "challenge_index": 0
        })
        assert response.status_code == 200
        data = response.json()
        assert "agent_responses" in data
        assert len(data["agent_responses"]) > 0
        assert "quest_complete" in data
        assert "memory_updated" in data

    def test_quest_respond_struggle_message(self):
        start_response = client.post("/api/quests/start", json={
            "user_id": "user-001",
            "quest_id": "mirror-valley"
        })
        session_id = start_response.json()["session_id"]

        response = client.post("/api/quests/respond", json={
            "session_id": session_id,
            "user_id": "user-001",
            "user_message": "I can't do this, it's too hard",
            "challenge_index": 0
        })
        assert response.status_code == 200
        data = response.json()
        # Struggle response should include Coach Agent
        roles = [r["role"] for r in data["agent_responses"]]
        assert "coach" in roles


# ─── PROGRESS ───
class TestProgressRoutes:

    def test_get_progress(self):
        response = client.get("/api/progress/user-001")
        assert response.status_code == 200
        data = response.json()
        assert data["user_id"] == "user-001"
        assert "level" in data
        assert "xp_total" in data
        assert "accuracy_trend" in data
        assert "milestones" in data

    def test_get_progress_not_found(self):
        response = client.get("/api/progress/nobody")
        assert response.status_code == 404


# ─── AI RECOMMENDATION ───
class TestAgentRoutes:

    def test_quest_recommendation(self):
        response = client.post("/api/agents/recommend-quest?user_id=user-001")
        assert response.status_code == 200
        data = response.json()
        assert "recommended_quest_id" in data
        assert "reason" in data
        assert "quest" in data
        assert data["quest"] is not None
        assert "agent" in data
