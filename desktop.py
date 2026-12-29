
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("ULVIS OS | Genesis")
root.geometry("900x550")
root.configure(bg="#101827")

title = tk.Label(
    root,
    text="ULVIS OS",
    font=("Arial", 32, "bold"),
    fg="#00e5ff",
    bg="#101827"
)
title.pack(pady=35)

subtitle = tk.Label(
    root,
    text="YOUR FUTURE. YOUR OS.",
    font=("Arial", 12),
    fg="white",
    bg="#101827"
)
subtitle.pack()

def ultron():
    messagebox.showinfo(
        "ULTRON",
        "Greetings. Systems analysis initiated."
    )

def jarvis():
    messagebox.showinfo(
        "JARVIS",
        "Hello! How may I assist you today?"
    )

def system():
    messagebox.showinfo(
        "ULVIS SYSTEM",
        "ULVIS OS Genesis 0.1.0"
    )

def make_button(label, command):
    tk.Button(
        root,
        text=label,
        command=command,
        font=("Arial", 14, "bold"),
        bg="#172b45",
        fg="#00e5ff",
        width=25,
        height=2
    ).pack(pady=10)

make_button("SYSTEM INFORMATION", system)
make_button("MEET ULTRON", ultron)
make_button("MEET JARVIS", jarvis)

footer = tk.Label(
    root,
    text="ULVIS GENESIS | DEVELOPMENT BUILD",
    fg="gray",
    bg="#101827"
)
footer.pack(side="bottom", pady=20)

root.mainloop()
