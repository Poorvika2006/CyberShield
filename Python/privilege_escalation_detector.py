
# CyberShield - Privilege Escalation Detector
# Implemented using Deterministic Finite Automata (DFA)

# 1. Define states
states = ["q0", "q1", "q2", "q3", "q4", "q5"]

# 2. Define input alphabet
alphabet = ["L", "P", "G", "D"]

# 3. Initial state
initial_state = "q0"

# 4. Final state
final_states = ["q4"]

# 5. Dead state
dead_state = "q5"

# 6. DFA transition table
transitions = {
    "q0": {"L": "q1", "P": "q5", "G": "q5", "D": "q5"},
    "q1": {"L": "q5", "P": "q2", "G": "q5", "D": "q5"},
    "q2": {"L": "q5", "P": "q5", "G": "q3", "D": "q5"},
    "q3": {"L": "q5", "P": "q5", "G": "q5", "D": "q4"},
    "q4": {"L": "q4", "P": "q4", "G": "q4", "D": "q4"},
    "q5": {"L": "q5", "P": "q5", "G": "q5", "D": "q5"}
}


# 7. Function to detect privilege escalation pattern
def detect_privilege_escalation(input_sequence):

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
        print("\nALERT: Suspicious privilege escalation sequence detected!")
        print("Final State:", current_state)
        print("Result: ACCEPTED")

    else:
        print("\nNo complete privilege escalation pattern detected.")
        print("Final State:", current_state)
        print("Result: REJECTED")


# 9. Main program
print("======================================")
print("            CYBERSHIELD")
print("   Privilege Escalation Detector")
print("======================================")

print("L = Login")
print("P = Privilege Request")
print("G = Privilege Granted")
print("D = Sensitive Data Access")

user_input = input("\nEnter event sequence: ")

detect_privilege_escalation(user_input.strip().upper())
