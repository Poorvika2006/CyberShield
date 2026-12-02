
# ==============================================
# CYBERSHIELD
# Automata-Based Cyberattack Sequence Detector
# Integrated DFA Application
# ==============================================

# Detector 1: Brute Force
brute_force = {
    "name": "Brute Force Attack Detector",
    "alphabet": ["F", "O"],
    "initial": "q0",
    "final": ["q4"],
    "transitions": {
        "q0": {"F": "q1", "O": "q0"},
        "q1": {"F": "q2", "O": "q0"},
        "q2": {"F": "q3", "O": "q0"},
        "q3": {"F": "q4", "O": "q0"},
        "q4": {"F": "q4", "O": "q4"}
    },
    "symbols": "F = Failed Login, O = Other Event"
}


# Detector 2: Privilege Escalation
privilege_escalation = {
    "name": "Privilege Escalation Detector",
    "alphabet": ["L", "P", "G", "D"],
    "initial": "q0",
    "final": ["q4"],
    "transitions": {
        "q0": {"L": "q1", "P": "q5", "G": "q5", "D": "q5"},
        "q1": {"L": "q5", "P": "q2", "G": "q5", "D": "q5"},
        "q2": {"L": "q5", "P": "q5", "G": "q3", "D": "q5"},
        "q3": {"L": "q5", "P": "q5", "G": "q5", "D": "q4"},
        "q4": {"L": "q4", "P": "q4", "G": "q4", "D": "q4"},
        "q5": {"L": "q5", "P": "q5", "G": "q5", "D": "q5"}
    },
    "symbols": "L = Login, P = Privilege Request, G = Privilege Granted, D = Sensitive Data Access"
}


# Detector 3: Data Exfiltration
data_exfiltration = {
    "name": "Data Exfiltration Detector",
    "alphabet": ["L", "F", "C", "U"],
    "initial": "q0",
    "final": ["q4"],
    "transitions": {
        "q0": {"L": "q1", "F": "q5", "C": "q5", "U": "q5"},
        "q1": {"L": "q5", "F": "q2", "C": "q5", "U": "q5"},
        "q2": {"L": "q5", "F": "q5", "C": "q3", "U": "q5"},
        "q3": {"L": "q5", "F": "q5", "C": "q5", "U": "q4"},
        "q4": {"L": "q4", "F": "q4", "C": "q4", "U": "q4"},
        "q5": {"L": "q5", "F": "q5", "C": "q5", "U": "q5"}
    },
    "symbols": "L = Login, F = File Access, C = Compression, U = Upload"
}


# ==============================================
# COMMON DFA SIMULATION FUNCTION
# ==============================================

def run_detector(detector):

    print("\n======================================")
    print(detector["name"])
    print("======================================")

    print("\nInput symbols:")
    print(detector["symbols"])

    sequence = input("\nEnter event sequence: ").strip().upper()

    if not sequence:
        print("Error: Empty sequence.")
        return

    current_state = detector["initial"]

    print("\nDFA TRANSITION LOG")
    print("--------------------------------------")
    print("Starting State:", current_state)

    for symbol in sequence:

        if symbol not in detector["alphabet"]:
            print("\nInvalid input symbol:", symbol)
            print("Allowed symbols:", detector["alphabet"])
            return

        next_state = detector["transitions"][current_state][symbol]

        print(
            "Input:", symbol,
            "| From:", current_state,
            "| To:", next_state
        )

        current_state = next_state

    print("--------------------------------------")
    print("Final State:", current_state)

    if current_state in detector["final"]:

        print("\n[ALERT] SUSPICIOUS PATTERN DETECTED")
        print("Result: ACCEPTED")

    else:

        print("\nNo complete suspicious pattern detected.")
        print("Result: REJECTED")

    print("======================================")


# ==============================================
# MAIN CYBERSHIELD MENU
# ==============================================

def main():

    while True:

        print("\n")
        print("======================================")
        print("          CYBERSHIELD")
        print(" Cyberattack Sequence Detector")
        print("======================================")

        print("\n1. Brute Force Attack Detection")
        print("2. Privilege Escalation Detection")
        print("3. Data Exfiltration Detection")
        print("4. Exit")

        choice = input("\nSelect an option (1-4): ").strip()

        if choice == "1":
            run_detector(brute_force)

        elif choice == "2":
            run_detector(privilege_escalation)

        elif choice == "3":
            run_detector(data_exfiltration)

        elif choice == "4":
            print("\nThank you for using CyberShield!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, 3 or 4.")


# Start application
if __name__ == "__main__":
    main()
