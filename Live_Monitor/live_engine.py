
from pathlib import Path
import sys
from datetime import datetime

# Locate the existing Python folder without moving any files.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PYTHON_FOLDER = PROJECT_ROOT / "Python"

sys.path.insert(0, str(PYTHON_FOLDER))

# Import the existing DFA definitions.
from cybershield import (
    brute_force,
    privilege_escalation,
    data_exfiltration
)


class LiveDetectionEngine:

    def __init__(self):

        # Connect each detector to its existing DFA.
        self.detectors = {
            "brute_force": brute_force,
            "privilege_escalation": privilege_escalation,
            "data_exfiltration": data_exfiltration
        }

        # Each detector maintains its own current state.
        self.current_states = {
            name: detector["initial"]
            for name, detector in self.detectors.items()
        }

        # Store all processed events.
        self.event_history = []

    def process_event(self, detector_name, symbol, description=""):

        # Check whether the detector exists.
        if detector_name not in self.detectors:
            raise ValueError("Unknown detector: " + detector_name)

        detector = self.detectors[detector_name]

        # Check whether the event symbol belongs to its alphabet.
        if symbol not in detector["alphabet"]:
            raise ValueError(
                f"Invalid symbol '{symbol}' for {detector['name']}"
            )

        # Get the previous state.
        previous_state = self.current_states[detector_name]

        # Apply the DFA transition.
        next_state = detector["transitions"][previous_state][symbol]

        # Save the new state.
        self.current_states[detector_name] = next_state

        # Check whether an attack has been detected.
        detected = next_state in detector["final"]

        # Create an event record.
        event_record = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "detector": detector["name"],
            "symbol": symbol,
            "description": description,
            "previous_state": previous_state,
            "current_state": next_state,
            "detected": detected
        }

        self.event_history.append(event_record)

        return event_record

    def reset_detector(self, detector_name):

        if detector_name not in self.detectors:
            raise ValueError("Unknown detector: " + detector_name)

        self.current_states[detector_name] = (
            self.detectors[detector_name]["initial"]
        )

    def reset_all(self):

        for name, detector in self.detectors.items():
            self.current_states[name] = detector["initial"]

        self.event_history.clear()
