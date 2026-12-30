
import tkinter as tk

root = tk.Tk()
root.title("QUANTUM INFINITY | GRAVITY LAB")
root.geometry("850x600")
root.configure(bg="#08051c")

canvas = tk.Canvas(
    root,
    width=800,
    height=400,
    bg="#030014",
    highlightthickness=0
)
canvas.pack(pady=15)

# Ground
canvas.create_line(
    0, 370, 800, 370,
    fill="#00eaff",
    width=3
)

# Ball
ball = canvas.create_oval(
    375, 30, 425, 80,
    fill="#00eaff",
    outline="white",
    width=2
)

gravity = 0.5
velocity = 0
running = False

def reset():
    global velocity, running
    running = False
    velocity = 0
    canvas.coords(ball, 375, 30, 425, 80)
    status.config(text="Ready to experiment!")

def start():
    global running
    if not running:
        running = True
        move_ball()

def move_ball():
    global velocity, running

    if not running:
        return

    velocity += gravity
    canvas.move(ball, 0, velocity)

    x1, y1, x2, y2 = canvas.coords(ball)

    if y2 >= 370:
        canvas.coords(ball, x1, 320, x2, 370)
        velocity = -velocity * 0.75

        if abs(velocity) < 1:
            velocity = 0
            running = False
            status.config(text="Experiment complete!")
            return

    root.after(20, move_ball)

title = tk.Label(
    root,
    text="QUANTUM INFINITY - GRAVITY LAB",
    fg="#00eaff",
    bg="#08051c",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

controls = tk.Frame(root, bg="#08051c")
controls.pack(pady=10)

tk.Button(
    controls,
    text="START EXPERIMENT",
    command=start,
    bg="#171044",
    fg="white",
    width=20
).pack(side="left", padx=10)

tk.Button(
    controls,
    text="RESET",
    command=reset,
    bg="#171044",
    fg="white",
    width=15
).pack(side="left", padx=10)

status = tk.Label(
    root,
    text="Ready to experiment!",
    fg="#c69bff",
    bg="#08051c",
    font=("Arial", 12)
)
status.pack(pady=10)

root.mainloop()
