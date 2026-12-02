
# CyberShield - Data Exfiltration Detector
# Implemented using Deterministic Finite Automata (DFA)

# 1. Define states
states = ["q0", "q1", "q2", "q3", "q4", "q5"]

# 2. Define input alphabet
alphabet = ["L", "F", "C", "U"]

# 3. Initial state
initial_state = "q0"

# 4. Final state
final_states = ["q4"]

# 5. Dead state
dead_state = "q5"

# 6. DFA transition table
transitions = {
    "q0": {"L": "q1", "F": "q5", "C": "q5", "U": "q5"},
    "q1": {"L": "q5", "F": "q2", "C": "q5", "U": "q5"},
    "q2": {"L": "q5", "F": "q5", "C": "q3", "U": "q5"},
    "q3": {"L": "q5", "F": "q5", "C": "q5", "U": "q4"},
    "q4": {"L": "q4", "F": "q4", "C": "q4", "U": "q4"},
    "q5": {"L": "q5", "F": "q5", "C": "q5", "U": "q5"}
}


# 7. Function to detect data exfiltration pattern
def detect_data_exfiltration(input_sequence):

    current_state = initial_state

    print("\nStarting DFA simulation")
    print("Initial State:", current_state)

    for symbol in input_sequence:

        if symbol not in alphabet:
            print("Invalid input:", symbol)
            return

        next_state = transitions[current_state][symbol]

        print(
            "Input:", symbol,
            "| Current State:", current_state,
            "| Next State:", next_state
        )

        current_state = next_state

    # 8. Check final state
    if current_state in final_states:
        print("\nALERT: Suspicious data exfiltration pattern detected!")
        print("Final State:", current_state)
        print("Result: ACCEPTED")

    else:
        print("\nNo complete data exfiltration pattern detected.")
        print("Final State:", current_state)
        print("Result: REJECTED")


# 9. Main program
print("======================================")
print("             CYBERSHIELD")
print("     Data Exfiltration Detector")
print("======================================")

print("L = Login")
print("F = File Access")
print("C = File Compression")
print("U = File Upload")

user_input = input("\nEnter event sequence: ")

detect_data_exfiltration(user_input.strip().upper())
