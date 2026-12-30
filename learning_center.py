
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("QUANTUM INFINITY | LEARNING CENTER")
root.geometry("850x650")
root.configure(bg="#050014")

lessons = {
    "Gravity": "Gravity is a force that attracts objects with mass. It keeps planets in orbit around stars.",
    "Black Holes": "A black hole is a region of space where gravity is so strong that even light cannot escape from inside its event horizon.",
    "Quantum Physics": "Quantum physics studies matter and energy at extremely tiny scales, such as atoms and particles.",
    "Relativity": "Einstein's relativity explains how space, time, motion and gravity are connected.",
    "Electricity": "Electricity involves electric charges and their movement through materials.",
    "Solar System": "Our solar system contains the Sun, eight planets, moons, asteroids and comets."
}

def show_lesson(topic):
    messagebox.showinfo(topic, lessons[topic])

title = tk.Label(
    root,
    text="QUANTUM INFINITY",
    font=("Arial", 30, "bold"),
    fg="#00eaff",
    bg="#050014"
)
title.pack(pady=30)

subtitle = tk.Label(
    root,
    text="PHYSICS LEARNING CENTER",
    font=("Arial", 17, "bold"),
    fg="#c69bff",
    bg="#050014"
)
subtitle.pack(pady=5)

description = tk.Label(
    root,
    text="Discover the secrets of the universe!",
    font=("Arial", 12),
    fg="white",
    bg="#050014"
)
description.pack(pady=15)

for topic in lessons:
    tk.Button(
        root,
        text=topic.upper(),
        command=lambda t=topic: show_lesson(t),
        font=("Arial", 12, "bold"),
        bg="#171044",
        fg="#00eaff",
        width=30,
        height=2
    ).pack(pady=6)

footer = tk.Label(
    root,
    text="LEARN • EXPLORE • DISCOVER",
    fg="#8888bb",
    bg="#050014"
)
footer.pack(side="bottom", pady=20)

root.mainloop()
