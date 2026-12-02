
from live_engine import LiveDetectionEngine

engine = LiveDetectionEngine()


def test_sequence(name, sequence, expected_state, expected_detection):
    engine.reset_all()

    result = None

    for symbol in sequence:
        result = engine.process_event(
            "data_exfiltration",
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


# Test 1: Complete data exfiltration sequence
test_sequence(
    "Test 1 - Complete exfiltration",
    ["L", "F", "C", "U"],
    "q4",
    True
)

# Test 2: Incomplete sequence
test_sequence(
    "Test 2 - Incomplete sequence",
    ["L", "F", "C"],
    "q3",
    False
)

# Test 3: Unrelated event interrupts sequence
test_sequence(
    "Test 3 - Sequence interrupted",
    ["L", "F", "X", "C", "U"],
    "q0",
    False
)

# Test 4: New login restarts sequence
test_sequence(
    "Test 4 - New login restarts sequence",
    ["L", "F", "L", "F", "C", "U"],
    "q4",
    True
)

# Test 5: Accepting state persists
test_sequence(
    "Test 5 - Accepting state persistence",
    ["L", "F", "C", "U", "X"],
    "q4",
    True
)

print("\nAll data exfiltration tests completed.")
