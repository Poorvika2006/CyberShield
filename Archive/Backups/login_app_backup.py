
import tkinter as tk
from tkinter import messagebox
from live_engine import LiveDetectionEngine


# Create the CyberShield detection engine.
engine = LiveDetectionEngine()

# Demo account credentials.
VALID_USERNAME = "admin"
VALID_PASSWORD = "admin123"


def update_monitor(event):
    """Display the event received by CyberShield."""

    event_log.insert(
        tk.END,
        f"{event['time']} | {event['symbol']} | "
        f"{event['previous_state']} -> {event['current_state']}"
    )

    event_log.see(tk.END)

    state_label.config(
        text=f"Current DFA State: {event['current_state']}"
    )

    if event["detected"]:
        status_label.config(
            text="ALERT: BRUTE FORCE ATTACK DETECTED!",
            fg="#ff5555"
        )
        messagebox.showwarning(
            "CyberShield Security Alert",
            "Four or more consecutive failed login attempts detected!"
        )
    else:
        status_label.config(
            text="Monitoring: No attack detected",
            fg="#55dd99"
        )


def login():
    username = username_entry.get().strip()
    password = password_entry.get()

    if not username or not password:
        messagebox.showerror(
            "Input Error",
            "Please enter both username and password."
        )
        return

    if username == VALID_USERNAME and password == VALID_PASSWORD:

        # Successful authentication generates O.
        event = engine.process_event(
            "brute_force",
            "O",
            "Successful login"
        )

        update_monitor(event)

        messagebox.showinfo(
            "Login Successful",
            "Welcome! Authentication successful."
        )

    else:

        # Failed authentication generates F.
        event = engine.process_event(
            "brute_force",
            "F",
            "Failed login"
        )

        update_monitor(event)

        password_entry.delete(0, tk.END)


def reset_monitor():
    """Reset the brute-force detector for a fresh test."""

    engine.reset_detector("brute_force")

    event_log.delete(0, tk.END)

    state_label.config(
        text="Current DFA State: q0"
    )

    status_label.config(
        text="Monitoring: No attack detected",
        fg="#55dd99"
    )


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("CyberShield - Login Application")
root.geometry("650x600")
root.configure(bg="#151923")
root.resizable(False, False)


# Heading
tk.Label(
    root,
    text="CyberShield",
    font=("Arial", 25, "bold"),
    bg="#151923",
    fg="#55aaff"
).pack(pady=(20, 5))

tk.Label(
    root,
    text="Secure Login and Real-Time Attack Monitoring",
    font=("Arial", 11),
    bg="#151923",
    fg="white"
).pack(pady=(0, 20))


# Login section
login_frame = tk.Frame(root, bg="#222938", padx=25, pady=20)
login_frame.pack(padx=30, fill="x")

tk.Label(
    login_frame,
    text="Username",
    bg="#222938",
    fg="white",
    font=("Arial", 11)
).pack(anchor="w")

username_entry = tk.Entry(
    login_frame,
    font=("Arial", 12),
    width=35
)
username_entry.pack(pady=(5, 15), fill="x")

tk.Label(
    login_frame,
    text="Password",
    bg="#222938",
    fg="white",
    font=("Arial", 11)
).pack(anchor="w")

password_entry = tk.Entry(
    login_frame,
    font=("Arial", 12),
    show="*",
    width=35
)
password_entry.pack(pady=(5, 15), fill="x")

tk.Button(
    login_frame,
    text="LOGIN",
    command=login,
    bg="#2878d0",
    fg="white",
    font=("Arial", 12, "bold"),
    relief="flat",
    padx=20,
    pady=8
).pack(fill="x")


# Monitoring section
monitor_frame = tk.Frame(root, bg="#222938", padx=20, pady=15)
monitor_frame.pack(padx=30, pady=20, fill="both", expand=True)

tk.Label(
    monitor_frame,
    text="LIVE SECURITY MONITOR",
    font=("Arial", 13, "bold"),
    bg="#222938",
    fg="#55aaff"
).pack(anchor="w")

state_label = tk.Label(
    monitor_frame,
    text="Current DFA State: q0",
    font=("Arial", 11, "bold"),
    bg="#222938",
    fg="white"
)
state_label.pack(anchor="w", pady=8)

status_label = tk.Label(
    monitor_frame,
    text="Monitoring: No attack detected",
    font=("Arial", 11, "bold"),
    bg="#222938",
    fg="#55dd99"
)
status_label.pack(anchor="w", pady=5)
tk.Button(
    monitor_frame,
    text="Reset Detector",
    command=reset_monitor,
    bg="#555d70",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    pady=6
).pack(fill="x", pady=(12, 0))

tk.Label(
    monitor_frame,
    text="Event History",
    bg="#222938",
    fg="white",
    font=("Arial", 10, "bold")
).pack(anchor="w", pady=(10, 5))

event_log = tk.Listbox(
    monitor_frame,
    height=7,
    font=("Consolas", 10),
    bg="#10141c",
    fg="#eeeeee",
    selectbackground="#2878d0"
)
event_log.pack(fill="both", expand=True)




root.mainloop()
