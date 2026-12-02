
from live_engine import LiveDetectionEngine

engine = LiveDetectionEngine()

def test_sequence(name, sequence, expected_state, expected_detection):
    engine.reset_all()

    result = None

    for symbol in sequence:
        result = engine.process_event(
            "privilege_escalation",
            symbol,
            "Edge-case test"
        )

    passed = (
        result["current_state"] == expected_state
        and result["detected"] == expected_detection
    )

    print(
        f"{name}: {'PASSED' if passed else 'FAILED'} "
        f"| Final state: {result['current_state']} "
        f"| Detected: {result['detected']}"
    )

    assert passed, f"{name} failed!"


# Test 1: Complete attack sequence
test_sequence(
    "Test 1 - Complete privilege escalation",
    ["L", "P", "G", "D"],
    "q4",
    True
)

# Test 2: Incomplete sequence
test_sequence(
    "Test 2 - Incomplete sequence",
    ["L", "P", "G"],
    "q3",
    False
)

# Test 3: Unrelated event interrupts sequence
test_sequence(
    "Test 3 - Sequence interrupted",
    ["L", "P", "X", "G", "D"],
    "q0",
    False
)

# Test 4: New login restarts sequence
test_sequence(
    "Test 4 - New login restarts sequence",
    ["L", "P", "L", "P", "G", "D"],
    "q4",
    True
)

# Test 5: Accepting state persists
test_sequence(
    "Test 5 - Accepting state persistence",
    ["L", "P", "G", "D", "X"],
    "q4",
    True
)

print("\nAll privilege escalation tests completed.")
