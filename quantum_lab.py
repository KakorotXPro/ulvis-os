
import tkinter as tk
import random
import math

WIDTH = 900
HEIGHT = 600

root = tk.Tk()
root.title("QUANTUM INFINITY | QUANTUM LAB")
root.geometry("950x700")
root.configure(bg="#050014")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#050014",
    highlightthickness=0
)
canvas.pack(pady=10)

canvas.create_text(
    WIDTH//2, 30,
    text="DOUBLE-SLIT EXPERIMENT",
    fill="#00eaff",
    font=("Arial", 24, "bold")
)

# Source
canvas.create_oval(
    65, 270, 105, 310,
    fill="#00eaff",
    outline="white"
)

canvas.create_text(
    85, 330,
    text="SOURCE",
    fill="white"
)

# Barrier with two slits
canvas.create_rectangle(
    390, 100, 410, 500,
    fill="#777799",
    outline=""
)

canvas.create_rectangle(
    385, 225, 415, 265,
    fill="#050014",
    outline=""
)

canvas.create_rectangle(
    385, 335, 415, 375,
    fill="#050014",
    outline=""
)

canvas.create_text(
    400, 530,
    text="DOUBLE SLIT",
    fill="white"
)

# Screen
canvas.create_rectangle(
    790, 100, 805, 500,
    fill="#00eaff",
    outline=""
)

canvas.create_text(
    797, 530,
    text="SCREEN",
    fill="white"
)

particles = []
pattern = []

def launch():
    y = random.randint(270, 310)

    particle = canvas.create_oval(
        95, y, 103, y+8,
        fill="#ffff55",
        outline=""
    )

    particles.append([particle, 103, y+4])

def animate():
    for p in particles[:]:
        obj, x, y = p

        x += 8
        y += random.uniform(-1.5, 1.5)

        canvas.coords(obj, x-4, y-4, x+4, y+4)

        p[1] = x
        p[2] = y

        if x > 790:
            canvas.delete(obj)
            particles.remove(p)

            screen_y = random.randint(100, 500)
            pattern.append(screen_y)

            canvas.create_oval(
                785, screen_y-2,
                795, screen_y+2,
                fill="#ffff55",
                outline=""
            )

    root.after(30, animate)

def fire_particles():
    for i in range(10):
        root.after(i*100, launch)

def reset():
    global pattern

    for p in particles:
        canvas.delete(p[0])

    particles.clear()
    pattern.clear()

    canvas.delete("dots")

    canvas.create_text(
        450, 570,
        text="Experiment reset",
        fill="#c69bff",
        tags="dots"
    )

buttons = tk.Frame(root, bg="#050014")
buttons.pack(pady=10)

tk.Button(
    buttons,
    text="FIRE PARTICLES",
    command=fire_particles,
    bg="#171044",
    fg="#00eaff",
    width=20
).pack(side="left", padx=10)

tk.Button(
    buttons,
    text="RESET",
    command=reset,
    bg="#171044",
    fg="white",
    width=12
).pack(side="left", padx=10)

animate()
root.mainloop()
