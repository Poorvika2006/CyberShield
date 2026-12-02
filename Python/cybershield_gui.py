
import tkinter as tk
from tkinter import ttk, messagebox

# Reuse the three existing DFA definitions
from cybershield import (
    brute_force,
    privilege_escalation,
    data_exfiltration
)

DETECTORS = {
    "Brute Force": brute_force,
    "Privilege Escalation": privilege_escalation,
    "Data Exfiltration": data_exfiltration
}

SAMPLES = {
    "Brute Force": "FFFF",
    "Privilege Escalation": "LPGD",
    "Data Exfiltration": "LFCU"
}


# ==========================================
# DFA SIMULATION ENGINE
# ==========================================

def simulate_dfa(detector, sequence):

    current_state = detector["initial"]
    trace = [("START", "-", current_state)]

    for symbol in sequence:

        if symbol not in detector["alphabet"]:
            return None, current_state, trace, symbol

        next_state = detector["transitions"][current_state][symbol]

        trace.append((symbol, current_state, next_state))
        current_state = next_state

    accepted = current_state in detector["final"]

    return accepted, current_state, trace, None


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("CyberShield | DFA Cyberattack Detector")
root.geometry("1050x720")
root.minsize(850, 620)
root.configure(bg="#0b1220")

# Theme and styling
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#172337",
    foreground="#e5e7eb",
    fieldbackground="#172337",
    rowheight=28,
    borderwidth=0
)

style.configure(
    "Treeview.Heading",
    background="#263750",
    foreground="white",
    font=("Segoe UI", 10, "bold")
)

style.configure(
    "TCombobox",
    padding=7
)

BG = "#0b1220"
PANEL = "#142137"
TEXT = "#e5e7eb"
MUTED = "#9ca3af"
GREEN = "#22c55e"
RED = "#ef4444"
BLUE = "#38bdf8"


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg="#111d32", padx=25, pady=18)
header.pack(fill="x")

tk.Label(
    header,
    text="🛡 CYBERSHIELD",
    font=("Segoe UI", 23, "bold"),
    fg="#38bdf8",
    bg="#111d32"
).pack(anchor="w")

tk.Label(
    header,
    text="AUTOMATA-BASED CYBERATTACK SEQUENCE DETECTOR",
    font=("Segoe UI", 9, "bold"),
    fg=MUTED,
    bg="#111d32"
).pack(anchor="w", pady=(5, 0))


# ==========================================
# MAIN CONTENT
# ==========================================

content = tk.Frame(root, bg=BG, padx=20, pady=20)
content.pack(fill="both", expand=True)

content.columnconfigure(0, weight=1)
content.columnconfigure(1, weight=2)
content.rowconfigure(0, weight=1)

# LEFT PANEL
left = tk.Frame(content, bg=PANEL, padx=20, pady=20)
left.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

tk.Label(
    left,
    text="DETECTOR CONFIGURATION",
    font=("Segoe UI", 12, "bold"),
    fg=TEXT,
    bg=PANEL
).pack(anchor="w", pady=(0, 15))

tk.Label(
    left,
    text="Select detector",
    fg=MUTED,
    bg=PANEL,
    font=("Segoe UI", 10)
).pack(anchor="w")

detector_var = tk.StringVar(value="Brute Force")

detector_box = ttk.Combobox(
    left,
    textvariable=detector_var,
    values=list(DETECTORS.keys()),
    state="readonly"
)
detector_box.pack(fill="x", pady=(7, 18))


tk.Label(
    left,
    text="EVENT SYMBOLS",
    font=("Segoe UI", 10, "bold"),
    fg=BLUE,
    bg=PANEL
).pack(anchor="w")

legend_label = tk.Label(
    left,
    text="",
    justify="left",
    wraplength=280,
    font=("Segoe UI", 10),
    fg=TEXT,
    bg=PANEL
)
legend_label.pack(anchor="w", pady=(8, 20))


tk.Label(
    left,
    text="Enter event sequence",
    fg=MUTED,
    bg=PANEL,
    font=("Segoe UI", 10)
).pack(anchor="w")

sequence_var = tk.StringVar()

sequence_entry = tk.Entry(
    left,
    textvariable=sequence_var,
    font=("Consolas", 16),
    bg="#263750",
    fg="white",
    insertbackground="white",
    relief="flat"
)
sequence_entry.pack(fill="x", ipady=10, pady=8)


def load_sample():
    selected = detector_var.get()
    sequence_var.set(SAMPLES[selected])


sample_button = tk.Button(
    left,
    text="Load Sample Sequence",
    command=load_sample,
    bg="#263750",
    fg=TEXT,
    activebackground="#354b68",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    pady=9
)
sample_button.pack(fill="x", pady=(5, 10))


# ==========================================
# RIGHT PANEL
# ==========================================

right = tk.Frame(content, bg=PANEL, padx=18, pady=18)
right.grid(row=0, column=1, sticky="nsew")

right.rowconfigure(2, weight=1)
right.columnconfigure(0, weight=1)

tk.Label(
    right,
    text="DETECTION RESULTS",
    font=("Segoe UI", 12, "bold"),
    fg=TEXT,
    bg=PANEL
).grid(row=0, column=0, sticky="w", pady=(0, 12))


result_label = tk.Label(
    right,
    text="AWAITING INPUT",
    font=("Segoe UI", 17, "bold"),
    fg=BLUE,
    bg="#263750",
    pady=15
)
result_label.grid(row=1, column=0, sticky="ew", pady=(0, 15))


tk.Label(
    right,
    text="DFA STATE TRANSITION LOG",
    font=("Segoe UI", 10, "bold"),
    fg=TEXT,
    bg=PANEL
).grid(row=2, column=0, sticky="nw")


trace_table = ttk.Treeview(
    right,
    columns=("symbol", "from", "to"),
    show="headings",
    height=9
)

trace_table.heading("symbol", text="INPUT")
trace_table.heading("from", text="CURRENT STATE")
trace_table.heading("to", text="NEXT STATE")

trace_table.column("symbol", width=90, anchor="center")
trace_table.column("from", width=130, anchor="center")
trace_table.column("to", width=130, anchor="center")

trace_table.grid(row=3, column=0, sticky="nsew", pady=10)


final_state_label = tk.Label(
    right,
    text="Final State: -",
    font=("Segoe UI", 11, "bold"),
    fg=TEXT,
    bg=PANEL
)
final_state_label.grid(row=4, column=0, sticky="w", pady=5)


# ==========================================
# ACTIVITY HISTORY
# ==========================================

history_frame = tk.Frame(root, bg=BG, padx=20, pady=0)
history_frame.pack(fill="x")

tk.Label(
    history_frame,
    text="SIMULATION HISTORY",
    font=("Segoe UI", 11, "bold"),
    fg=TEXT,
    bg=BG
).pack(anchor="w", pady=(0, 8))

history_table = ttk.Treeview(
    history_frame,
    columns=("detector", "sequence", "result", "state"),
    show="headings",
    height=4
)

for col, heading in [
    ("detector", "DETECTOR"),
    ("sequence", "INPUT"),
    ("result", "RESULT"),
    ("state", "FINAL STATE")
]:
    history_table.heading(col, text=heading)
    history_table.column(col, width=180, anchor="center")

history_table.pack(fill="x")


# ==========================================
# UPDATE SYMBOL LEGEND
# ==========================================

def update_legend(event=None):

    selected = detector_var.get()
    detector = DETECTORS[selected]

    legend_label.config(
        text=detector["symbols"]
    )

    sequence_var.set("")
    clear_results()


def clear_results():

    for item in trace_table.get_children():
        trace_table.delete(item)

    result_label.config(
        text="AWAITING INPUT",
        fg=BLUE
    )

    final_state_label.config(text="Final State: -")


detector_box.bind("<<ComboboxSelected>>", update_legend)


# ==========================================
# RUN DETECTOR
# ==========================================

def run_detection():

    selected = detector_var.get()
    detector = DETECTORS[selected]

    sequence = sequence_var.get().strip().upper()

    if not sequence:
        messagebox.showwarning(
            "Input Required",
            "Please enter an event sequence."
        )
        return

    accepted, final_state, trace, invalid = simulate_dfa(
        detector, sequence
    )

    for item in trace_table.get_children():
        trace_table.delete(item)

    if invalid is not None:

        result_label.config(
            text=f"INVALID SYMBOL: {invalid}",
            fg=RED
        )

        final_state_label.config(
            text="Simulation stopped because of invalid input."
        )

        return

    for symbol, source, destination in trace:

        trace_table.insert(
            "",
            "end",
            values=(symbol, source, destination)
        )

    final_state_label.config(
        text=f"Final State: {final_state}"
    )

    if accepted:

        result_label.config(
            text="⚠ SUSPICIOUS PATTERN DETECTED",
            fg=GREEN
        )

        result = "ACCEPTED"

    else:

        result_label.config(
            text="✓ PATTERN NOT DETECTED",
            fg=RED
        )

        result = "REJECTED"

    history_table.insert(
        "",
        "end",
        values=(
            selected,
            sequence,
            result,
            final_state
        )
    )


run_button = tk.Button(
    left,
    text="▶ RUN DFA DETECTION",
    command=run_detection,
    bg="#087ea4",
    fg="white",
    activebackground="#0b9ac8",
    activeforeground="white",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    cursor="hand2",
    pady=12
)
run_button.pack(fill="x", pady=(12, 5))


clear_button = tk.Button(
    left,
    text="Clear Current Results",
    command=clear_results,
    bg="#263750",
    fg=TEXT,
    relief="flat",
    cursor="hand2",
    pady=9
)
clear_button.pack(fill="x", pady=5)


# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="CyberShield | Educational DFA Simulation | Python + JFLAP",
    bg="#111d32",
    fg=MUTED,
    font=("Segoe UI", 9),
    pady=9
)
footer.pack(fill="x")


# INITIALIZE APPLICATION
update_legend()

root.mainloop()
