
import tkinter as tk
import math
import random

WIDTH = 850
HEIGHT = 650

root = tk.Tk()
root.title("QUANTUM INFINITY | BLACK HOLE LAB")
root.geometry("900x720")
root.configure(bg="#030014")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#030014",
    highlightthickness=0
)
canvas.pack(pady=10)

cx, cy = WIDTH // 2, HEIGHT // 2

# Stars
for i in range(250):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    canvas.create_oval(
        x, y, x+2, y+2,
        fill="white",
        outline=""
    )

# Accretion disk
canvas.create_oval(
    cx-180, cy-65,
    cx+180, cy+65,
    outline="#ff7b24",
    width=8
)

canvas.create_oval(
    cx-140, cy-48,
    cx+140, cy+48,
    outline="#ffcc55",
    width=4
)

# Black hole
canvas.create_oval(
    cx-65, cy-65,
    cx+65, cy+65,
    fill="black",
    outline="#a54bff",
    width=4
)

# Title
canvas.create_text(
    cx, 35,
    text="BLACK HOLE SIMULATOR",
    fill="#00eaff",
    font=("Arial", 25, "bold")
)

canvas.create_text(
    cx, 75,
    text="EXPLORE EXTREME GRAVITY",
    fill="#c69bff",
    font=("Arial", 12)
)

# Orbiting particle
particle = canvas.create_oval(
    cx+150, cy-8,
    cx+166, cy+8,
    fill="#00eaff",
    outline="white"
)

angle = 0

def animate():
    global angle

    angle += 0.035

    radius = 155
    x = cx + math.cos(angle) * radius
    y = cy + math.sin(angle) * radius * 0.30

    canvas.coords(
        particle,
        x-8, y-8,
        x+8, y+8
    )

    root.after(20, animate)

animate()

canvas.create_text(
    cx, 610,
    text="A simplified visual model of a black hole",
    fill="white",
    font=("Arial", 11)
)

root.mainloop()
