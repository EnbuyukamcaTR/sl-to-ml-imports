"""
Basic Tkinter GUI example
Works on Python 3.4+ (tkinter is built into the standard library)
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Basic GUI Example")
root.geometry("350x300")

# ---------- Dropdown menu ----------
tk.Label(root, text="Choose an option:").pack(pady=(10, 0))

dropdown_var = tk.StringVar(root)
dropdown_var.set("Option 1")  # default value
dropdown = ttk.Combobox(
    root,
    textvariable=dropdown_var,
    values=["Option 1", "Option 2", "Option 3"],
    state="readonly"
)
dropdown.pack(pady=5)

# ---------- Toggle button ----------
toggle_state = tk.BooleanVar(value=False)

def toggle():
    toggle_state.set(not toggle_state.get())
    toggle_btn.config(text="ON" if toggle_state.get() else "OFF")

toggle_btn = tk.Button(root, text="OFF", width=10, command=toggle)
toggle_btn.pack(pady=10)

# ---------- Input box ----------
tk.Label(root, text="Enter some text:").pack()
input_box = tk.Entry(root, width=30)
input_box.pack(pady=5)

# ---------- Output text ----------
output_label = tk.Label(root, text="Output will appear here", wraplength=300, fg="blue")
output_label.pack(pady=10)

# ---------- Action button ----------
def do_something():
    chosen = dropdown_var.get()
    state = "ON" if toggle_state.get() else "OFF"
    text = input_box.get()
    output_label.config(
        text="You picked '{}', toggle is {}, and typed: '{}'".format(chosen, state, text)
    )

action_btn = tk.Button(root, text="Run", command=do_something)
action_btn.pack(pady=10)

root.mainloop()
