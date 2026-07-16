"""
Voxaria — Part 1 Verification Script
Run from repo root: python verify.py
Checks quest_agent physics_params, orchestrator lumira delta, and
surfaces all real bugs before pytest runs.
"""
import sys
import asyncio
import json
import traceback

# ── Add repo root to path ──
sys.path.insert(0, '.')

print("=" * 65)
print("VOXARIA VERIFICATION SCRIPT")
print("=" * 65)

# ══════════════════════════════════════════════════════════════
# CHECK 1: quest_agent.py — physics_params schema
# ══════════════════════════════════════════════════════════════
print("\n[CHECK 1] quest_agent.get_opening() → physics_params schema")
print("-" * 65)
try:
    from agents.quest_agent import QuestAgent, QUEST_DATA, PHYSICS_PROFILES, get_available_quests

    agent = QuestAgent({"hero_name": "Mohan"})

    for quest_id in ["crystal-caves", "mirror-valley", "shadow-market", "hush-throne"]:
        result = agent.get_opening(quest_id)
        pp = result.get("physics_params")
        if pp is None:
            print(f"  FAIL  {quest_id}: physics_params is None")
        else:
            required_keys = {"mode", "force_scale", "spawn_conditions", "ui_label", "instruction"}
            missing = required_keys - set(pp.keys())
            if missing:
                print(f"  FAIL  {quest_id}: missing keys {missing}")
            else:
                print(f"  PASS  {quest_id}: mode={pp['mode']!r} force_scale={pp['force_scale']} label={pp['ui_label']!r}")

    print("\n  Full physics_params for crystal-caves:")
    opening = agent.get_opening("crystal-caves")
    print(json.dumps(opening["physics_params"], indent=4))

except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# ══════════════════════════════════════════════════════════════
# CHECK 2: orchestrator — asyncio.coroutine bug detection
# ══════════════════════════════════════════════════════════════
print("\n[CHECK 2] orchestrator.py — asyncio.coroutine() usage (KNOWN BUG)")
print("-" * 65)
import inspect
with open("agents/orchestrator.py") as f:
    orch_src = f.read()

if "asyncio.coroutine" in orch_src:
    line_nums = [i+1 for i, l in enumerate(orch_src.splitlines()) if "asyncio.coroutine" in l]
    print(f"  FAIL  asyncio.coroutine() found at lines {line_nums}")
    print(f"        This was removed in Python 3.11. initialize_session() will crash.")
    print(f"        Fix: replace with direct call since get_opening() is synchronous.")
else:
    print(f"  PASS  No asyncio.coroutine() usage found.")

# ══════════════════════════════════════════════════════════════
# CHECK 3: orchestrator — memory_agent method name mismatch
# ══════════════════════════════════════════════════════════════
print("\n[CHECK 3] orchestrator calls vs memory_agent actual methods")
print("-" * 65)
# orchestrator calls: log_quest_complete(quest_id, physics_score, lumira_mood)  [3 args]
# memory_agent has:   log_quest_complete(quest_id, xp_earned)                   [2 args]
# orchestrator calls: get_context_panel(user_id)  — does this method exist?
# orchestrator calls: write(user_id, dict)        — does this method exist?

from agents.memory_agent import MemoryAgent
ma = MemoryAgent()

checks = [
    ("get_context_panel", "called by orchestrator initialize_session()"),
    ("write",             "called by orchestrator handle_message()"),
    ("respond",           "called by orchestrator handle_message() (memory intent)"),
]
for method_name, context in checks:
    exists = hasattr(ma, method_name)
    status = "PASS" if exists else "FAIL — METHOD MISSING"
    print(f"  {status}  MemoryAgent.{method_name}()  ({context})")

# Check log_quest_complete signature
import inspect as ins
sig = ins.signature(ma.log_quest_complete)
params = list(sig.parameters.keys())
print(f"\n  MemoryAgent.log_quest_complete signature: {params}")
print(f"  orchestrator calls it with: (quest_id, physics_score, lumira_mood)  [3 positional args]")
if len(params) < 3:
    print(f"  FAIL  Signature mismatch — orchestrator will crash with TypeError")
else:
    print(f"  PASS  Signature matches")

# ══════════════════════════════════════════════════════════════
# CHECK 4: Lumira mood delta — two calls, different scores
# ══════════════════════════════════════════════════════════════
print("\n[CHECK 4] Lumira mood delta — two consecutive calls with different scores")
print("-" * 65)
try:
    from agents.orchestrator import AgentOrchestrator

    orch = AgentOrchestrator("test-user-001", {"hero_name": "Mohan", "completed_quests": []})

    # Call _lumira_delta directly (it's synchronous, no await needed)
    initial_mood = orch._lumira_mood
    print(f"  Initial mood: {initial_mood}")

    delta1 = orch._lumira_delta(physics_score=20, amplitude=0.1)
    orch._lumira_mood = min(100, orch._lumira_mood + delta1)
    print(f"  After call 1 (score=20, amp=0.1): delta={delta1}, mood={orch._lumira_mood}, state={orch._lumira_state_label()!r}")

    delta2 = orch._lumira_delta(physics_score=80, amplitude=0.4)
    orch._lumira_mood = min(100, orch._lumira_mood + delta2)
    print(f"  After call 2 (score=80, amp=0.4): delta={delta2}, mood={orch._lumira_mood}, state={orch._lumira_state_label()!r}")

    if delta2 > delta1:
        print(f"  PASS  Higher score/amplitude produces larger delta ({delta1} < {delta2})")
    else:
        print(f"  FAIL  Delta did not increase with higher score ({delta1} vs {delta2})")

    # Verify it's not hardcoded
    delta3 = orch._lumira_delta(physics_score=0, amplitude=0.0)
    print(f"  Call 3 (score=0, amp=0.0): delta={delta3}")
    if delta3 < delta2:
        print(f"  PASS  Zero-input gives minimum delta ({delta3}) — not hardcoded")
    else:
        print(f"  FAIL  Zero-input gives same delta as high-input — may be hardcoded")

except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# ══════════════════════════════════════════════════════════════
# CHECK 5: get_available_quests — act gating logic
# ══════════════════════════════════════════════════════════════
print("\n[CHECK 5] get_available_quests() — act gating")
print("-" * 65)
try:
    result_none = get_available_quests([])
    result_act1 = get_available_quests(["crystal-caves"])
    result_act2 = get_available_quests(["crystal-caves", "mirror-valley"])

    def check_locks(label, result):
        act3 = result.get("act3", [])
        locked = [q["id"] for q in act3 if q.get("locked")]
        unlocked = [q["id"] for q in act3 if not q.get("locked")]
        print(f"  {label}: act3 locked={locked}, unlocked={unlocked}")

    check_locks("No completions", result_none)
    check_locks("Act I done    ", result_act1)
    check_locks("Act I+II done ", result_act2)

    # Verify hush-throne stays locked unless act2 complete
    hush_locked_none = any(q["id"] == "hush-throne" and q["locked"] for q in result_none.get("act3", []))
    hush_locked_act1 = any(q["id"] == "hush-throne" and q["locked"] for q in result_act1.get("act3", []))
    hush_unlocked_act2 = any(q["id"] == "hush-throne" and not q["locked"] for q in result_act2.get("act3", []))

    print(f"\n  hush-throne locked with 0 completions: {hush_locked_none} (expected True)")
    print(f"  hush-throne locked with only Act I:    {hush_locked_act1} (expected True)")
    print(f"  hush-throne unlocked with Act I+II:    {hush_unlocked_act2} (expected True)")

    if hush_locked_none and hush_locked_act1 and hush_unlocked_act2:
        print("  PASS  Act gating logic correct")
    else:
        print("  FAIL  Act gating logic incorrect")

except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# ══════════════════════════════════════════════════════════════
# CHECK 6: coach_agent — methods called by orchestrator
# ══════════════════════════════════════════════════════════════
print("\n[CHECK 6] CoachAgent methods called by orchestrator")
print("-" * 65)
try:
    from agents.coach_agent import CoachAgent
    ca = CoachAgent()
    for method_name in ["get_session_opening", "respond_to_struggle", "respond"]:
        exists = hasattr(ca, method_name)
        print(f"  {'PASS' if exists else 'FAIL — MISSING'}  CoachAgent.{method_name}()")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

print("\n" + "=" * 65)
print("VERIFICATION COMPLETE — see FAIL items above for bugs to fix")
print("=" * 65)
