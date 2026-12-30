
import tkinter as tk
import math

root = tk.Tk()
root.title("QUANTUM INFINITY | SOLAR SYSTEM")
root.geometry("900x700")
root.configure(bg="#030014")

canvas = tk.Canvas(
    root,
    width=850,
    height=600,
    bg="#030014",
    highlightthickness=0
)
canvas.pack(pady=15)

cx, cy = 425, 300

# Sun
canvas.create_oval(
    cx-35, cy-35, cx+35, cy+35,
    fill="#ffcc33",
    outline="#ff8800",
    width=4
)

canvas.create_text(
    cx, cy+55,
    text="SUN",
    fill="white",
    font=("Arial", 11, "bold")
)

# Planet data: name, orbit, size, colour, speed
planets = [
    ("Mercury", 75, 7, "#aaaaaa", 0.045),
    ("Venus", 115, 11, "#e6b566", 0.025),
    ("Earth", 160, 13, "#1688ff", 0.018),
    ("Mars", 205, 10, "#ff5533", 0.014),
    ("Jupiter", 265, 22, "#d6a477", 0.009)
]

planet_objects = []

for name, orbit, size, colour, speed in planets:

    canvas.create_oval(
        cx-orbit, cy-orbit,
        cx+orbit, cy+orbit,
        outline="#39345c"
    )

    planet = canvas.create_oval(
        cx-size, cy-size,
        cx+size, cy+size,
        fill=colour,
        outline="white"
    )

    label = canvas.create_text(
        cx, cy-orbit-size-12,
        text=name,
        fill="white",
        font=("Arial", 9)
    )

    planet_objects.append(
        (planet, label, name, orbit, size, speed, 0)
    )

canvas.create_text(
    cx, 25,
    text="QUANTUM INFINITY - SOLAR SYSTEM",
    fill="#00eaff",
    font=("Arial", 20, "bold")
)

def animate():
    global planet_objects

    updated = []

    for planet, label, name, orbit, size, speed, angle in planet_objects:

        angle += speed

        x = cx + math.cos(angle) * orbit
        y = cy + math.sin(angle) * orbit

        canvas.coords(
            planet,
            x-size, y-size,
            x+size, y+size
        )

        canvas.coords(
            label,
            x, y-orbit*0.0-size-12
        )

        updated.append(
            (planet, label, name, orbit, size, speed, angle)
        )

    planet_objects = updated
    root.after(30, animate)

animate()
root.mainloop()
