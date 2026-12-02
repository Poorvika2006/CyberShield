\# CyberShield

\## Automata-Based Cyberattack Sequence Detector



\### 1. Project Overview



CyberShield is an automata-based cyberattack sequence detection system that uses Deterministic Finite Automata (DFA) to identify suspicious sequences of security-related events.



The system implements three independent detectors:



1\. Brute-force login detection

2\. Privilege escalation sequence detection

3\. Data exfiltration sequence detection



A Python-based event-processing engine updates the DFA states as events occur. A local login application generates events and displays detection results through a live dashboard.



\### 2. Problem Statement



Traditional security monitoring systems may require complex infrastructure and sophisticated detection mechanisms. This project demonstrates how formal language concepts and finite automata can be used to identify predefined suspicious event sequences.



The objective is to build a simple, understandable and demonstrable detection system using DFA state transitions.



\### 3. Project Objectives



\- Apply Deterministic Finite Automata to cybersecurity event sequences.

\- Develop independent detectors for three attack patterns.

\- Process events incrementally rather than requiring a complete sequence as input.

\- Display detector states and security alerts through a graphical interface.

\- Maintain event history and support CSV export.

\- Validate the implementation through automated testing.



\### 4. Technologies Used



| Technology | Purpose |

|---|---|

| Python | DFA implementation and application logic |

| Tkinter | Graphical user interface |

| JFLAP | DFA design and visualization |

| CSV | Event-history export |

| PowerShell | Execution and testing environment |



\### 5. System Architecture



The system consists of the following components:



1\. \*\*Event Generation:\*\* The local login application generates events through login attempts and simulated security-action buttons.

2\. \*\*Event Processing:\*\* The live detection engine receives the generated events.

3\. \*\*DFA Detection:\*\* Each event is processed by the corresponding DFA.

4\. \*\*State Transition:\*\* The detector moves from its current state to the next state according to its transition table.

5\. \*\*Alert Generation:\*\* Reaching an accepting state indicates that the configured suspicious sequence has been detected.

6\. \*\*Dashboard:\*\* The application displays event statistics, detector activity and security alerts.

7\. \*\*CSV Export:\*\* Event records can be exported for further analysis.



\### 6. DFA Implementations



\#### 6.1 Brute-Force Login Detector



\*\*Objective:\*\* Detect four or more consecutive failed login attempts.



Alphabet:



\- F – Failed login

\- O – Other event



State progression:



q0 → q1 → q2 → q3 → q4



Each F advances the automaton by one state. An O before detection resets the sequence to q0. State q4 is the accepting state and remains accepting.



\#### 6.2 Privilege Escalation Detector



\*\*Objective:\*\* Detect the sequence of login, privilege request, privilege granted and sensitive data access.



Alphabet:



\- L – Login

\- P – Privilege request

\- G – Privilege granted

\- D – Sensitive data access

\- X – Unrelated event



Target sequence:



L → P → G → D



The DFA reaches accepting state q4 when the complete sequence is detected. State q4 is absorbing.



\#### 6.3 Data Exfiltration Detector



\*\*Objective:\*\* Detect a sequence involving login, file access, file compression and upload.



Alphabet:



\- L – Login

\- F – File access

\- C – File compression

\- U – File upload

\- X – Unrelated event



Target sequence:



L → F → C → U



The DFA reaches accepting state q4 when the complete sequence is detected. State q4 is absorbing.



\### 7. Implementation Details



The project contains two main implementation areas.



\*\*Python folder\*\*

\- `cybershield.py` – Core DFA definitions and detection logic.

\- `cybershield\_gui.py` – Original graphical DFA interface.

\- Individual detector files – Separate detector implementations.



\*\*Live\_Monitor folder\*\*

\- `live\_engine.py` – Maintains detector states and processes incoming events.

\- `login\_app.py` – Local event-generating login application with the live dashboard.

\- Test scripts – Validate individual detectors, integration and engine safety.



\*\*JFLAP folder\*\*



Contains the three DFA models used to visualize the automata.



\### 8. Dashboard Features



The live application provides:



\- Login interface for generating authentication events.

\- Simulated privilege-related security actions.

\- Simulated file-access, compression and upload actions.

\- Live detector-state updates.

\- Total event counter.

\- Attack detection counter.

\- Normal event counter.

\- Active detector count.

\- Centralized security alert history.

\- CSV event-history export.

\- Reset functionality.



\### 9. Testing and Validation



The implementation was tested using:



\- Brute-force edge-case testing.

\- Privilege escalation edge-case testing.

\- Data exfiltration edge-case testing.

\- Integration testing of all three detectors.

\- Engine safety testing.



\*\*Recorded results: 31 out of 31 checks passed.\*\*



Detailed test cases and outputs are maintained in the `Test\_Cases` folder.



\### 10. Project Limitations



\- The application is a local academic prototype, not a production security monitoring solution.

\- Login events are generated through the local demonstration application.

\- Privilege escalation and data exfiltration events are simulated through application controls.

\- The system does not monitor actual operating-system privilege changes or real network/file transfers.

\- The DFA detectors identify only the predefined event patterns.



\### 11. Future Enhancements



\- Integration with actual system authentication logs.

\- Monitoring of real file and network activity.

\- Additional DFA-based attack detectors.

\- Persistent storage of event history.

\- Integration with external security monitoring platforms.



\### 12. Conclusion



CyberShield demonstrates the practical application of Deterministic Finite Automata in cybersecurity event-sequence detection. By combining formal automata models with Python-based event processing and a graphical dashboard, the project provides an understandable prototype for detecting predefined suspicious activity patterns.

