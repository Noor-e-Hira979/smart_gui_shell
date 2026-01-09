import tkinter as tk
from shell_engine import run_command
from safe_mode import toggle_safe_mode, SAFE_MODE
from analytics import get_stats

root = tk.Tk()
root.title("Intelligent Adaptive GUI Shell")
root.geometry("950x600")
root.configure(bg="#1e1e1e")

# ===== Output Terminal =====
output = tk.Text(root, bg="#1e1e1e", fg="#ffffff",
                 font=("Consolas", 11), insertbackground="white")
output.pack(expand=True, fill="both", padx=10, pady=10)

# ===== Input Bar =====
entry = tk.Entry(root, bg="#2d2d2d", fg="white",
                 font=("Consolas", 12), insertbackground="white")
entry.pack(fill="x", padx=10)

# ===== Status Bar =====
status = tk.Label(root, text="Safe Mode: ON",
                  bg="#111111", fg="lightgreen", anchor="w")
status.pack(fill="x")

# ===== Button Panel =====
btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack(pady=5)

def execute(event=None):
    cmd = entry.get()
    output.insert("end", f"> {cmd}\n")
    result = run_command(cmd)
    output.insert("end", result + "\n")
    output.see("end")
    entry.delete(0, "end")

def clear_screen():
    output.delete("1.0", "end")

def toggle_safe():
    toggle_safe_mode()
    status.config(
        text=f"Safe Mode: {'ON' if SAFE_MODE else 'OFF'}",
        fg="lightgreen" if SAFE_MODE else "red"
    )

def show_analytics():
    stats = get_stats()
    output.insert("end", "\n--- Command Usage Analytics ---\n")
    for k, v in stats.items():
        output.insert("end", f"{k} : {v}\n")

tk.Button(btn_frame, text="Run", command=execute).pack(side="left", padx=5)
tk.Button(btn_frame, text="Clear", command=clear_screen).pack(side="left", padx=5)
tk.Button(btn_frame, text="Toggle Safe Mode", command=toggle_safe).pack(side="left", padx=5)
tk.Button(btn_frame, text="Analytics", command=show_analytics).pack(side="left", padx=5)

entry.bind("<Return>", execute)

output.insert("end", "Welcome to Intelligent Adaptive GUI Shell\nType commands below...\n\n")

root.mainloop()
