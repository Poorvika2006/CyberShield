

\# CyberShield – Test Results



\## 1. Brute-Force Detection



| Test | Input Sequence | Expected State | Expected Result | Status |

|---|---|---|---|---|

| 1 | F F F | q3 | No detection | PASS |

| 2 | F F F F | q4 | Attack detected | PASS |

| 3 | F F O F | q1 | No detection | PASS |

| 4 | F F F F O | q4 | Attack remains detected | PASS |



\## 2. Privilege Escalation Detection



| Test | Input Sequence | Expected State | Expected Result | Status |

|---|---|---|---|---|

| 1 | L P G D | q4 | Attack detected | PASS |

| 2 | L P G | q3 | No detection | PASS |

| 3 | L P X G D | q0 | No detection | PASS |

| 4 | L P L P G D | q4 | Attack detected | PASS |

| 5 | L P G D X | q4 | Attack remains detected | PASS |



\## 3. Data Exfiltration Detection



| Test | Input Sequence | Expected State | Expected Result | Status |

|---|---|---|---|---|

| 1 | L F C U | q4 | Attack detected | PASS |

| 2 | L F C | q3 | No detection | PASS |

| 3 | L F X C U | q0 | No detection | PASS |

| 4 | L F L F C U | q4 | Attack detected | PASS |

| 5 | L F C U X | q4 | Attack remains detected | PASS |



\## 4. Integration Testing



| Test | Scenario | Expected Detector | Expected State | Status |

|---|---|---|---|---|

| 1 | Four failed logins | Brute force | q4 | PASS |

| 2 | Login → Request → Grant → Sensitive access | Privilege escalation | q4 | PASS |

| 3 | Login → File access → Compression → Upload | Data exfiltration | q4 | PASS |



All three detectors were checked for each scenario. Event routing produced 12 records per four-action scenario.



\## 5. Engine Safety Testing



| Test | Description | Expected Result | Status |

|---|---|---|---|

| 1 | Invalid detector name | Reject input | PASS |

| 2 | Invalid symbol | Reject input | PASS |

| 3 | Invalid input preserves state | State unchanged | PASS |

| 4 | Individual detector reset | Return to q0 | PASS |

| 5 | Complete engine reset | Reset all states and clear history | PASS |



\## 6. Overall Result



\- Brute-force edge cases: 4/4 passed

\- Privilege escalation edge cases: 5/5 passed

\- Data exfiltration edge cases: 5/5 passed

\- Integration checks: 12/12 passed

\- Engine safety checks: 5/5 passed



Total: 31/31 checks passed.



Note: These results represent the tests executed on the local CyberShield implementation.



