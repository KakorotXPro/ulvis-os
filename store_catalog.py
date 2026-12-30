
import tkinter as tk
from tkinter import messagebox

APPS = [
    ("Gravity Simulator", "Mechanics", "Explore gravity and falling objects."),
    ("Solar System", "Astronomy", "Explore planets and their orbits."),
    ("Black Hole Explorer", "Space", "Discover event horizons and black holes."),
    ("Quantum Lab", "Quantum Physics", "Explore particles and quantum ideas."),
    ("Electricity Lab", "Electricity", "Learn about electric circuits."),
    ("Magnetism Lab", "Magnetism", "Explore magnetic fields."),
    ("Relativity Explorer", "Relativity", "Discover space and time."),
    ("Galaxy Explorer", "Astronomy", "Explore galaxies and stars.")
]

root = tk.Tk()
root.title("QUANTUM INFINITY | PHYSICS STORE")
root.geometry("850x650")
root.configure(bg="#080B20")

title = tk.Label(
    root,
    text="🌌 QUANTUM INFINITY",
    font=("Arial", 26, "bold"),
    fg="#BFA7FF",
    bg="#080B20"
)
title.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="PHYSICS STORE  |  Explore beyond limits",
    font=("Arial", 12),
    fg="white",
    bg="#080B20"
)
subtitle.pack(pady=5)

search = tk.Entry(root, font=("Arial", 13), width=35)
search.pack(pady=15)
search.insert(0, "Search physics apps...")

categories = [
    "All", "Mechanics", "Astronomy", "Space",
    "Quantum Physics", "Electricity", "Magnetism", "Relativity"
]

selected = tk.StringVar(value="All")

category_menu = tk.OptionMenu(
    root, selected, *categories
)
category_menu.config(
    bg="#24204B", fg="white",
    font=("Arial", 11),
    highlightthickness=0
)
category_menu.pack(pady=5)

catalog = tk.Frame(root, bg="#080B20")
catalog.pack(fill="both", expand=True, padx=25, pady=20)


def show_apps():
    for widget in catalog.winfo_children():
        widget.destroy()

    query = search.get().lower()
    category = selected.get()

    for name, group, description in APPS:
        if query == "search physics apps...":
            query = ""

        if category != "All" and group != category:
            continue

        if query and query not in name.lower():
            continue

        card = tk.Frame(
            catalog,
            bg="#171936",
            padx=15,
            pady=12
        )
        card.pack(fill="x", pady=6)

        tk.Label(
            card,
            text="🚀 " + name,
            font=("Arial", 14, "bold"),
            fg="#CBB9FF",
            bg="#171936"
        ).pack(anchor="w")

        tk.Label(
            card,
            text=group + "  |  " + description,
            font=("Arial", 10),
            fg="white",
            bg="#171936"
        ).pack(anchor="w", pady=5)

        tk.Button(
            card,
            text="Explore",
            bg="#5541A8",
            fg="white",
            command=lambda n=name: messagebox.showinfo(
                n, "Welcome to " + n + "!"
            )
        ).pack(anchor="e")


tk.Button(
    root,
    text="SEARCH",
    command=show_apps,
    bg="#7655D9",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=5)

show_apps()

root.mainloop()
