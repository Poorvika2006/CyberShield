
from live_engine import LiveDetectionEngine

engine = LiveDetectionEngine()

def test_sequence(name, sequence, expected_state, expected_detection):
    engine.reset_all()

    result = None

    for symbol in sequence:
        result = engine.process_event(
            "brute_force",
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


# Test 1: Three consecutive failed logins
test_sequence(
    "Test 1 - Three failures",
    ["F", "F", "F"],
    "q3",
    False
)

# Test 2: Four consecutive failed logins
test_sequence(
    "Test 2 - Four failures",
    ["F", "F", "F", "F"],
    "q4",
    True
)

# Test 3: An unrelated event resets an incomplete sequence
test_sequence(
    "Test 3 - Reset by other event",
    ["F", "F", "O", "F"],
    "q1",
    False
)

# Test 4: Accepting state remains accepting
test_sequence(
    "Test 4 - Accepting state persistence",
    ["F", "F", "F", "F", "O"],
    "q4",
    True
)

print("\nAll brute-force edge-case tests completed.")
