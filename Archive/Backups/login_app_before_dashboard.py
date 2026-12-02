import tkinter as tk
from tkinter import messagebox
from live_engine import LiveDetectionEngine

# ------------------------------------------------
# CYBERSHIELD CONFIGURATION
# ------------------------------------------------

engine = LiveDetectionEngine()

VALID_USERNAME = "admin"
VALID_PASSWORD = "admin123"

BG = "#151923"
PANEL = "#222938"
BLUE = "#55aaff"
GREEN = "#55dd99"
RED = "#ff5555"
WHITE = "white"

state_labels = {}
status_labels = {}


# ------------------------------------------------
# EVENT PROCESSING
# ------------------------------------------------

def send_events(symbols, description):
    """Send one application event to the relevant DFA detectors."""

    for detector_name, symbol in symbols.items():

        event = engine.process_event(
            detector_name,
            symbol,
            description
        )

        event_log.insert(
            tk.END,
            f"{event['time']} | {detector_name} | "
            f"{symbol} | {event['previous_state']} -> "
            f"{event['current_state']}"
        )
        event_log.see(tk.END)

        state_labels[detector_name].config(
            text=f"State: {event['current_state']}"
        )

        if event["detected"]:
            status_labels[detector_name].config(
                text="ATTACK DETECTED!",
                fg=RED
            )

            messagebox.showwarning(
                "CyberShield Security Alert",
                f"{event['detector']} detected!"
            )


# ------------------------------------------------
# LOGIN EVENTS
# ------------------------------------------------

def login():
    username = username_entry.get().strip()
    password = password_entry.get()

    if not username or not password:
        messagebox.showerror(
            "Input Error",
            "Enter username and password."
        )
        return

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        send_events(
            {
                "brute_force": "O",
                "privilege_escalation": "L",
                "data_exfiltration": "L"
            },
            "Successful login"
        )

        messagebox.showinfo(
            "Login Successful",
            "Welcome! Authentication successful."
        )

    else:
        send_events(
            {
                "brute_force": "F",
                "privilege_escalation": "X",
                "data_exfiltration": "X"
            },
            "Failed login"
        )

        password_entry.delete(0, tk.END)


# ------------------------------------------------
# PRIVILEGE ESCALATION EVENTS
# ------------------------------------------------

def privilege_request():
    send_events(
        {
            "brute_force": "O",
            "privilege_escalation": "P",
            "data_exfiltration": "X"
        },
        "Privilege request"
    )


def privilege_granted():
    send_events(
        {
            "brute_force": "O",
            "privilege_escalation": "G",
            "data_exfiltration": "X"
        },
        "Privilege granted"
    )


def sensitive_access():
    send_events(
        {
            "brute_force": "O",
            "privilege_escalation": "D",
            "data_exfiltration": "X"
        },
        "Sensitive data access"
    )


# ------------------------------------------------
# DATA EXFILTRATION EVENTS
# ------------------------------------------------

def file_access():
    send_events(
        {
            "brute_force": "O",
            "privilege_escalation": "X",
            "data_exfiltration": "F"
        },
        "File access"
    )


def file_compression():
    send_events(
        {
            "brute_force": "O",
            "privilege_escalation": "X",
            "data_exfiltration": "C"
        },
        "File compression"
    )


def file_upload():
    send_events(
        {
            "brute_force": "O",
            "privilege_escalation": "X",
            "data_exfiltration": "U"
        },
        "File upload"
    )


# ------------------------------------------------
# RESET
# ------------------------------------------------

def reset_all():
    engine.reset_all()
    event_log.delete(0, tk.END)

    for name in state_labels:
        state_labels[name].config(text="State: q0")
        status_labels[name].config(
            text="Monitoring: No attack detected",
            fg=GREEN
        )


# ------------------------------------------------
# GUI HELPERS
# ------------------------------------------------

def make_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg="#2878d0",
        fg=WHITE,
        activebackground="#3989e0",
        activeforeground=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=8,
        pady=7
    )


def make_detector_panel(parent, title, name):
    frame = tk.Frame(
        parent,
        bg=PANEL,
        padx=12,
        pady=10
    )
    frame.pack(fill="x", pady=5)

    tk.Label(
        frame,
        text=title,
        bg=PANEL,
        fg=BLUE,
        font=("Arial", 12, "bold")
    ).pack(anchor="w")

    state = tk.Label(
        frame,
        text="State: q0",
        bg=PANEL,
        fg=WHITE,
        font=("Arial", 10, "bold")
    )
    state.pack(anchor="w", pady=3)

    status = tk.Label(
        frame,
        text="Monitoring: No attack detected",
        bg=PANEL,
        fg=GREEN,
        font=("Arial", 10, "bold")
    )
    status.pack(anchor="w")

    state_labels[name] = state
    status_labels[name] = status

    return frame


# ------------------------------------------------
# MAIN WINDOW
# ------------------------------------------------

root = tk.Tk()
root.title("CyberShield - Live Attack Monitoring")
root.geometry("1000x750")
root.minsize(700, 500)
root.configure(bg=BG)


# ------------------------------------------------
# SCROLLABLE APPLICATION AREA
# ------------------------------------------------

container = tk.Frame(root, bg=BG)
container.pack(fill="both", expand=True)

canvas = tk.Canvas(
    container,
    bg=BG,
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    container,
    orient="vertical",
    command=canvas.yview
)

scrollable_frame = tk.Frame(canvas, bg=BG)

canvas_window = canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)


def update_scroll_region(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))


def update_canvas_width(event):
    canvas.itemconfigure(canvas_window, width=event.width)


scrollable_frame.bind("<Configure>", update_scroll_region)
canvas.bind("<Configure>", update_canvas_width)

canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)


def mouse_wheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


canvas.bind_all("<MouseWheel>", mouse_wheel)


# ------------------------------------------------
# HEADER
# ------------------------------------------------

heading = tk.Label(
    scrollable_frame,
    text="CyberShield",
    font=("Arial", 26, "bold"),
    bg=BG,
    fg=BLUE
)
heading.pack(pady=(12, 2))

tk.Label(
    scrollable_frame,
    text="Automata-Based Cyberattack Sequence Detector",
    font=("Arial", 11),
    bg=BG,
    fg=WHITE
).pack(pady=(0, 10))


# RESET BUTTON - INSIDE THE SCROLLABLE FRAME

make_button(
    scrollable_frame,
    "RESET ALL DETECTORS",
    reset_all
).pack(fill="x", padx=20, pady=(0, 12))


# ------------------------------------------------
# LOGIN PANEL
# ------------------------------------------------

login_frame = tk.Frame(
    scrollable_frame,
    bg=PANEL,
    padx=15,
    pady=10
)
login_frame.pack(fill="x", padx=20, pady=5)

tk.Label(
    login_frame,
    text="LOGIN APPLICATION",
    bg=PANEL,
    fg=BLUE,
    font=("Arial", 12, "bold")
).pack(anchor="w")

tk.Label(
    login_frame,
    text="Username",
    bg=PANEL,
    fg=WHITE
).pack(anchor="w", pady=(5, 0))

username_entry = tk.Entry(login_frame, font=("Arial", 11))
username_entry.pack(fill="x", pady=3)

tk.Label(
    login_frame,
    text="Password",
    bg=PANEL,
    fg=WHITE
).pack(anchor="w")

password_entry = tk.Entry(
    login_frame,
    font=("Arial", 11),
    show="*"
)
password_entry.pack(fill="x", pady=3)

make_button(
    login_frame,
    "LOGIN",
    login
).pack(fill="x", pady=7)


# ------------------------------------------------
# DETECTOR PANELS
# ------------------------------------------------

detector_frame = tk.Frame(scrollable_frame, bg=BG)
detector_frame.pack(fill="x", padx=20)

brute_panel = make_detector_panel(
    detector_frame,
    "1. BRUTE FORCE DETECTOR",
    "brute_force"
)

privilege_panel = make_detector_panel(
    detector_frame,
    "2. PRIVILEGE ESCALATION DETECTOR",
    "privilege_escalation"
)

data_panel = make_detector_panel(
    detector_frame,
    "3. DATA EXFILTRATION DETECTOR",
    "data_exfiltration"
)


# ------------------------------------------------
# PRIVILEGE EVENT BUTTONS
# These controls belong inside privilege_panel.
# ------------------------------------------------

tk.Label(
    privilege_panel,
    text="Demo Events:",
    bg=PANEL,
    fg=WHITE
).pack(anchor="w", pady=(5, 2))

for text, command in [
    ("Privilege Request (P)", privilege_request),
    ("Privilege Granted (G)", privilege_granted),
    ("Sensitive Data Access (D)", sensitive_access)
]:
    make_button(
        privilege_panel,
        text,
        command
    ).pack(fill="x", pady=2)


# ------------------------------------------------
# DATA EXFILTRATION EVENT BUTTONS
# These controls belong inside data_panel.
# ------------------------------------------------

tk.Label(
    data_panel,
    text="Demo Events:",
    bg=PANEL,
    fg=WHITE
).pack(anchor="w", pady=(5, 2))

for text, command in [
    ("File Access (F)", file_access),
    ("File Compression (C)", file_compression),
    ("File Upload (U)", file_upload)
]:
    make_button(
        data_panel,
        text,
        command
    ).pack(fill="x", pady=2)


# ------------------------------------------------
# EVENT HISTORY - INSIDE THE SCROLLABLE FRAME
# ------------------------------------------------

history_frame = tk.Frame(
    scrollable_frame,
    bg=PANEL,
    padx=12,
    pady=10
)
history_frame.pack(
    fill="x",
    padx=20,
    pady=8
)

tk.Label(
    history_frame,
    text="LIVE EVENT HISTORY",
    bg=PANEL,
    fg=BLUE,
    font=("Arial", 12, "bold")
).pack(anchor="w")

event_log = tk.Listbox(
    history_frame,
    height=10,
    bg="#10141c",
    fg=WHITE,
    font=("Consolas", 9)
)
event_log.pack(fill="both", expand=True, pady=5)


# ------------------------------------------------
# START APPLICATION
# ------------------------------------------------

root.mainloop()
