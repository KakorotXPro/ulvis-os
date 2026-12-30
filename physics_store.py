
import tkinter as tk
import random

WIDTH = 1000
HEIGHT = 720

root = tk.Tk()
root.title("QUANTUM INFINITY | PHYSICS STORE")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg="#030014")

canvas = tk.Canvas(
    root,
    bg="#030014",
    highlightthickness=0
)
canvas.pack(fill="both", expand=True)

# Galaxy background
for i in range(350):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.choice([1, 2, 3])

    canvas.create_oval(
        x, y, x + size, y + size,
        fill="white",
        outline=""
    )

# Cosmic title
canvas.create_text(
    500, 65,
    text="QUANTUM INFINITY",
    fill="#00eaff",
    font=("Arial", 34, "bold")
)

canvas.create_text(
    500, 110,
    text="PHYSICS STORE",
    fill="#c69bff",
    font=("Arial", 19, "bold")
)

canvas.create_text(
    500, 150,
    text="EXPLORE THE LAWS OF THE UNIVERSE",
    fill="white",
    font=("Arial", 11)
)

# Physics categories
categories = [
    ("QUANTUM PHYSICS", "Explore atoms and particles"),
    ("ASTRONOMY", "Discover stars and galaxies"),
    ("MECHANICS", "Understand motion and forces"),
    ("ELECTRICITY", "Explore circuits and energy"),
    ("MAGNETISM", "Discover magnetic fields"),
    ("RELATIVITY", "Explore space and time"),
    ("SPACE EXPLORATION", "Discover the universe"),
    ("PHYSICS LAB", "Explore virtual experiments")
]

def open_category(name, description):
    window = tk.Toplevel(root)
    window.title(name)
    window.geometry("450x300")
    window.configure(bg="#100a30")

    tk.Label(
        window,
        text=name,
        font=("Arial", 22, "bold"),
        fg="#00eaff",
        bg="#100a30"
    ).pack(pady=35)

    tk.Label(
        window,
        text=description,
        font=("Arial", 12),
        fg="white",
        bg="#100a30"
    ).pack(pady=10)

    tk.Label(
        window,
        text="Welcome to your physics universe!",
        font=("Arial", 11),
        fg="#c69bff",
        bg="#100a30"
    ).pack(pady=20)

# Category buttons
for index, (name, description) in enumerate(categories):
    row = index // 2
    column = index % 2

    button = tk.Button(
        root,
        text=name,
        command=lambda n=name, d=description:
            open_category(n, d),
        font=("Arial", 12, "bold"),
        bg="#171044",
        fg="#00eaff",
        activebackground="#342080",
        activeforeground="white",
        width=27,
        height=2,
        relief="flat"
    )

    canvas.create_window(
        300 + column * 400,
        250 + row * 85,
        window=button
    )

canvas.create_text(
    500, 640,
    text="QUANTUM INFINITY | SCIENCE BEYOND LIMITS",
    fill="#8888bb",
    font=("Arial", 10)
)

root.mainloop()
