
# CyberShield - Brute Force Attack Detector
# Implementation using Deterministic Finite Automata (DFA)

# 1. Define the DFA states
states = ["q0", "q1", "q2", "q3", "q4"]

# 2. Define the input alphabet
alphabet = ["F", "O"]

# 3. Define the initial state
initial_state = "q0"

# 4. Define the accepting state
final_states = ["q4"]

# 5. Define the DFA transition table
transitions = {
    "q0": {"F": "q1", "O": "q0"},
    "q1": {"F": "q2", "O": "q0"},
    "q2": {"F": "q3", "O": "q0"},
    "q3": {"F": "q4", "O": "q0"},
    "q4": {"F": "q4", "O": "q4"}
}


# 6. Function to process an input sequence
def detect_brute_force(input_sequence):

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

    # 7. Check whether the final state is accepting
    if current_state in final_states:
        print("\nALERT: Brute-force attack pattern detected!")
        print("Final State:", current_state)
        print("Result: ACCEPTED")
    else:
        print("\nNo brute-force pattern detected.")
        print("Final State:", current_state)
        print("Result: REJECTED")


# 8. Take input from the user
print("===================================")
print("       CYBERSHIELD")
print(" Brute Force Attack Detector")
print("===================================")

print("F = Failed Login")
print("O = Other Event")

user_input = input("\nEnter event sequence: ")

detect_brute_force(user_input.strip().upper())
