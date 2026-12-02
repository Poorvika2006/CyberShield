
from live_engine import LiveDetectionEngine

DETECTORS = [
    "brute_force",
    "privilege_escalation",
    "data_exfiltration"
]


def send_app_action(engine, symbols, description):
    """Simulate the same event routing used by login_app.py."""

    for detector_name in DETECTORS:
        engine.process_event(
            detector_name,
            symbols[detector_name],
            description
        )


def run_test(name, actions, expected_states):
    engine = LiveDetectionEngine()

    for symbols, description in actions:
        send_app_action(engine, symbols, description)

    print(f"\n{name}")

    passed = True

    for detector_name, expected_state in expected_states.items():
        actual_state = engine.current_states[detector_name]

        detected = (
            actual_state in engine.detectors[detector_name]["final"]
        )

        expected_detection = (
            expected_state
            in engine.detectors[detector_name]["final"]
        )

        result = (
            actual_state == expected_state
            and detected == expected_detection
        )

        print(
            f"{detector_name}: "
            f"{'PASSED' if result else 'FAILED'} "
            f"| State: {actual_state} "
            f"| Detected: {detected}"
        )

        passed = passed and result

    expected_event_count = len(actions) * 3
    event_count_ok = len(engine.event_history) == expected_event_count

    print(
        f"Event routing: "
        f"{'PASSED' if event_count_ok else 'FAILED'} "
        f"| Expected: {expected_event_count} "
        f"| Actual: {len(engine.event_history)}"
    )

    passed = passed and event_count_ok

    assert passed, f"{name} failed!"

    return True


# ------------------------------------------------
# TEST 1: BRUTE-FORCE ATTACK
# ------------------------------------------------

brute_actions = [
    (
        {
            "brute_force": "F",
            "privilege_escalation": "X",
            "data_exfiltration": "X"
        },
        "Failed login"
    )
] * 4

run_test(
    "TEST 1 - BRUTE FORCE",
    brute_actions,
    {
        "brute_force": "q4",
        "privilege_escalation": "q0",
        "data_exfiltration": "q0"
    }
)


# ------------------------------------------------
# TEST 2: PRIVILEGE ESCALATION ATTACK
# ------------------------------------------------

privilege_actions = [
    (
        {
            "brute_force": "O",
            "privilege_escalation": "L",
            "data_exfiltration": "L"
        },
        "Successful login"
    ),
    (
        {
            "brute_force": "O",
            "privilege_escalation": "P",
            "data_exfiltration": "X"
        },
        "Privilege request"
    ),
    (
        {
            "brute_force": "O",
            "privilege_escalation": "G",
            "data_exfiltration": "X"
        },
        "Privilege granted"
    ),
    (
        {
            "brute_force": "O",
            "privilege_escalation": "D",
            "data_exfiltration": "X"
        },
        "Sensitive data access"
    )
]

run_test(
    "TEST 2 - PRIVILEGE ESCALATION",
    privilege_actions,
    {
        "brute_force": "q0",
        "privilege_escalation": "q4",
        "data_exfiltration": "q0"
    }
)


# ------------------------------------------------
# TEST 3: DATA EXFILTRATION ATTACK
# ------------------------------------------------

exfiltration_actions = [
    (
        {
            "brute_force": "O",
            "privilege_escalation": "L",
            "data_exfiltration": "L"
        },
        "Successful login"
    ),
    (
        {
            "brute_force": "O",
            "privilege_escalation": "X",
            "data_exfiltration": "F"
        },
        "File access"
    ),
    (
        {
            "brute_force": "O",
            "privilege_escalation": "X",
            "data_exfiltration": "C"
        },
        "File compression"
    ),
    (
        {
            "brute_force": "O",
            "privilege_escalation": "X",
            "data_exfiltration": "U"
        },
        "File upload"
    )
]

run_test(
    "TEST 3 - DATA EXFILTRATION",
    exfiltration_actions,
    {
        "brute_force": "q0",
        "privilege_escalation": "q0",
        "data_exfiltration": "q4"
    }
)

print("\nALL INTEGRATION TESTS PASSED!")
