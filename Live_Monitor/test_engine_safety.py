
from live_engine import LiveDetectionEngine

engine = LiveDetectionEngine()

# Test 1: Unknown detector
try:
    engine.process_event("unknown_detector", "F")
    print("Test 1: FAILED")
except ValueError:
    print("Test 1 - Invalid detector: PASSED")


# Test 2: Invalid symbol
try:
    engine.process_event("brute_force", "Z")
    print("Test 2: FAILED")
except ValueError:
    print("Test 2 - Invalid symbol: PASSED")


# Test 3: Invalid symbol must not change the state
engine.reset_all()
engine.process_event("brute_force", "F")

try:
    engine.process_event("brute_force", "Z")
except ValueError:
    pass

assert engine.current_states["brute_force"] == "q1"
print("Test 3 - Invalid input preserves state: PASSED")


# Test 4: Reset individual detector
engine.process_event("brute_force", "F")
engine.reset_detector("brute_force")

assert engine.current_states["brute_force"] == "q0"
print("Test 4 - Individual detector reset: PASSED")


# Test 5: Reset all detectors and history
engine.process_event("brute_force", "F")
engine.process_event("privilege_escalation", "L")
engine.reset_all()

all_reset = all(
    engine.current_states[name] == detector["initial"]
    for name, detector in engine.detectors.items()
)

history_cleared = len(engine.event_history) == 0

assert all_reset and history_cleared
print("Test 5 - Complete engine reset: PASSED")

print("\nALL ENGINE SAFETY TESTS COMPLETED!")
