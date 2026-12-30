
import tkinter as tk
import random

WIDTH = 1000
HEIGHT = 700

root = tk.Tk()
root.title("QUANTUM INFINITY - GALAXY")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg="#030010")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#030010",
    highlightthickness=0
)
canvas.pack()

stars = []

# Create stars
for i in range(180):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    speed = random.uniform(0.5, 2.5)
    size = random.randint(1, 3)

    star = canvas.create_oval(
        x, y, x + size, y + size,
        fill="white",
        outline=""
    )

    stars.append((star, speed, size))

# Galaxy title
canvas.create_text(
    WIDTH // 2, 80,
    text="QUANTUM INFINITY",
    fill="#00eaff",
    font=("Arial", 32, "bold")
)

canvas.create_text(
    WIDTH // 2, 125,
    text="EXPLORE BEYOND LIMITS",
    fill="#c7aaff",
    font=("Arial", 13)
)

# Infinity symbol
canvas.create_text(
    WIDTH // 2, 300,
    text="∞",
    fill="#00eaff",
    font=("Arial", 120, "bold")
)

def animate():
    for star, speed, size in stars:
        canvas.move(star, 0, speed)

        x1, y1, x2, y2 = canvas.coords(star)

        if y1 > HEIGHT:
            new_x = random.randint(0, WIDTH)
            canvas.coords(
                star,
                new_x, 0,
                new_x + size, size
            )

    root.after(30, animate)

animate()
root.mainloop()
