"""
Voxaria - Verification Script (ASCII-safe, no emoji)
Run: python verify2.py
"""
import sys, json, traceback, inspect
sys.path.insert(0, '.')

PASS = "PASS"
FAIL = "FAIL"

print("=" * 60)
print("VOXARIA VERIFICATION - raw output")
print("=" * 60)

# CHECK 1 - abstract method
print("\n[CHECK 1] QuestAgent - abstract run() method")
try:
    from agents.quest_agent import QuestAgent, QUEST_DATA, PHYSICS_PROFILES, get_available_quests
    abstract_methods = getattr(QuestAgent, '__abstractmethods__', set())
    if abstract_methods:
        print(f"  {FAIL}: abstract methods not implemented: {abstract_methods}")
    else:
        print(f"  {PASS}: no unimplemented abstract methods")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# CHECK 2 - physics_params from QUEST_DATA
print("\n[CHECK 2] physics_params present in QUEST_DATA for all quests")
try:
    required_keys = {"mode", "force_scale", "spawn_conditions", "ui_label", "instruction"}
    for qid in ["crystal-caves", "whispering-shore", "mirror-valley", "shadow-market", "echoing-peaks", "hush-throne"]:
        q = QUEST_DATA.get(qid, {})
        pp = q.get("physics_params")
        if pp is None:
            print(f"  {FAIL}: {qid}: physics_params is None")
        else:
            missing = required_keys - set(pp.keys())
            if missing:
                print(f"  {FAIL}: {qid}: missing keys {missing}")
            else:
                print(f"  {PASS}: {qid}: mode={repr(pp['mode'])} force_scale={pp['force_scale']}")
    # Print full example
    example = QUEST_DATA["crystal-caves"]["physics_params"]
    print("\n  crystal-caves physics_params:")
    print(json.dumps(example, indent=4))
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# CHECK 3 - asyncio.coroutine bug
print("\n[CHECK 3] asyncio.coroutine() in orchestrator.py (removed Python 3.11)")
try:
    with open("agents/orchestrator.py", encoding="utf-8") as f:
        src = f.read()
    if "asyncio.coroutine" in src:
        lines = [i+1 for i, l in enumerate(src.splitlines()) if "asyncio.coroutine" in l]
        print(f"  {FAIL}: asyncio.coroutine() found at lines {lines}")
        print(f"         This will raise DeprecationError/AttributeError on Python 3.10+")
    else:
        print(f"  {PASS}: no asyncio.coroutine() found")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# CHECK 4 - MemoryAgent missing methods
print("\n[CHECK 4] MemoryAgent methods called by orchestrator")
try:
    from agents.memory_agent import MemoryAgent
    ma = MemoryAgent()
    for method_name in ["get_context_panel", "write", "respond", "log_quest_complete"]:
        if hasattr(ma, method_name):
            try:
                sig = str(inspect.signature(getattr(ma, method_name)))
            except Exception:
                sig = "(?)"
            print(f"  {PASS}: MemoryAgent.{method_name}{sig}")
        else:
            print(f"  {FAIL}: MemoryAgent.{method_name}() DOES NOT EXIST")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# CHECK 5 - log_quest_complete signature mismatch
print("\n[CHECK 5] MemoryAgent.log_quest_complete() signature vs orchestrator call")
try:
    sig = inspect.signature(ma.log_quest_complete)
    params = [p for p in sig.parameters.keys() if p != "self"]
    print(f"  Actual params  : {params}")
    print(f"  Orchestrator   : (quest_id, physics_score, lumira_mood) = 3 args")
    if len(params) < 3:
        print(f"  {FAIL}: only {len(params)} param(s) — will raise TypeError")
    else:
        print(f"  {PASS}: signature matches")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# CHECK 6 - CoachAgent methods
print("\n[CHECK 6] CoachAgent methods called by orchestrator")
try:
    from agents.coach_agent import CoachAgent
    ca = CoachAgent()
    for method_name in ["get_session_opening", "respond_to_struggle", "respond"]:
        exists = hasattr(ca, method_name)
        print(f"  {PASS if exists else FAIL + ' MISSING'}: CoachAgent.{method_name}()")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# CHECK 7 - Lumira delta
print("\n[CHECK 7] Lumira mood delta - two calls with different scores")
try:
    from agents.orchestrator import AgentOrchestrator
    o = AgentOrchestrator("test-u", {"hero_name": "Mohan", "completed_quests": []})
    d1 = o._lumira_delta(physics_score=10, amplitude=0.05)
    d2 = o._lumira_delta(physics_score=80, amplitude=0.5)
    d3 = o._lumira_delta(physics_score=0, amplitude=0.0)
    print(f"  score=10, amp=0.05 -> delta={d1}")
    print(f"  score=80, amp=0.50 -> delta={d2}")
    print(f"  score=0,  amp=0.00 -> delta={d3}")
    o._lumira_mood = 0
    o._lumira_mood = min(100, o._lumira_mood + d1)
    state1 = o._lumira_state_label()
    o._lumira_mood = min(100, o._lumira_mood + d2)
    state2 = o._lumira_state_label()
    print(f"  After call 1: mood={d1} state={repr(state1)}")
    print(f"  After call 2: mood={d1+d2} state={repr(state2)}")
    if d2 > d1 and d1 > d3:
        print(f"  {PASS}: delta scales with score/amplitude, not hardcoded")
    else:
        print(f"  {FAIL}: delta does not scale correctly")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

# CHECK 8 - Act gating
print("\n[CHECK 8] get_available_quests() act gating")
try:
    r0 = get_available_quests([])
    r1 = get_available_quests(["crystal-caves"])
    r2 = get_available_quests(["crystal-caves", "mirror-valley"])

    def locked(r, act):
        return [q["id"] for q in r.get(f"act{act}", []) if q.get("locked")]
    def unlocked(r, act):
        return [q["id"] for q in r.get(f"act{act}", []) if not q.get("locked")]

    print(f"  0 complete  -> act3 locked={locked(r0,3)}")
    print(f"  Act1 done   -> act3 locked={locked(r1,3)}")
    print(f"  Act1+2 done -> act3 unlocked={unlocked(r2,3)}")

    hush_locked_none = any(q["id"]=="hush-throne" and q["locked"] for q in r0.get("act3",[]))
    hush_locked_act1 = any(q["id"]=="hush-throne" and q["locked"] for q in r1.get("act3",[]))
    hush_unlocked_act2 = any(q["id"]=="hush-throne" and not q["locked"] for q in r2.get("act3",[]))
    overall = hush_locked_none and hush_locked_act1 and hush_unlocked_act2
    print(f"  hush-throne locked with 0  completions: {hush_locked_none}")
    print(f"  hush-throne locked with Act1 only:      {hush_locked_act1}")
    print(f"  hush-throne unlocked with Act1+2:       {hush_unlocked_act2}")
    print(f"  {PASS if overall else FAIL}: act gating {'correct' if overall else 'BROKEN'}")
except Exception as e:
    print(f"  EXCEPTION: {e}")
    traceback.print_exc()

print("\n" + "=" * 60)
print("END OF VERIFICATION")
print("=" * 60)
