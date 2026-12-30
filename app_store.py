
import tkinter as tk
import random

# QUANTUM INFINITY
# Cosmic App Store - Genesis Edition

root = tk.Tk()
root.title("QUANTUM INFINITY")
root.geometry("1000x700")
root.configure(bg="#050014")

canvas = tk.Canvas(
    root,
    bg="#050014",
    highlightthickness=0
)
canvas.pack(fill="both", expand=True)

# Galaxy background
canvas.create_oval(
    150, 80, 850, 650,
    fill="#160b40", outline=""
)

canvas.create_oval(
    280, 130, 780, 570,
    fill="#25105c", outline=""
)

canvas.create_oval(
    380, 200, 680, 480,
    fill="#321078", outline=""
)

# Cosmic energy clouds
for i in range(100):
    x = random.randint(0, 1000)
    y = random.randint(0, 700)
    r = random.randint(2, 9)

    color = random.choice([
        "#321078",
        "#182c70",
        "#47145f",
        "#103c65"
    ])

    canvas.create_oval(
        x-r, y-r, x+r, y+r,
        fill=color,
        outline=""
    )

# Stars
for i in range(300):
    x = random.randint(0, 1000)
    y = random.randint(0, 700)
    size = random.choice([1, 2, 2, 3])

    canvas.create_oval(
        x, y, x+size, y+size,
        fill="white",
        outline=""
    )

# Main title
canvas.create_text(
    500, 75,
    text="QUANTUM INFINITY",
    fill="#00eaff",
    font=("Arial",  thirty :=  thirty if False else  thirty if False else 30, "bold")
)

canvas.create_text(
    500, 120,
    text="EXPLORE BEYOND LIMITS",
    fill="#c7aaff",
    font=("Arial", 12, "bold")
)

# Infinity symbol
canvas.create_text(
    500, 205,
    text="∞",
    fill="#00eaff",
    font=("Arial", 100, "bold")
)

canvas.create_text(
    500, 290,
    text="YOUR DIGITAL UNIVERSE",
    fill="white",
    font=("Arial", 18, "bold")
)

# App store sections
apps = [
    ("AI UNIVERSE", "Artificial Intelligence"),
    ("PHYSICS STORE", "Physics and Science"),
    ("GAME GALAXY", "Games and Entertainment"),
    ("TECH WORLD", "Technology and Tools")
]

def open_app(name):
    message = tk.Toplevel(root)
    message.title(name)
    message.geometry("400x200")
    message.configure(bg="#10102d")

    tk.Label(
        message,
        text=name,
        fg="#00eaff",
        bg="#10102d",
        font=("Arial", 20, "bold")
    ).pack(pady=30)

    tk.Label(
        message,
        text="Welcome to " + name + "!",
        fg="white",
        bg="#10102d",
        font=("Arial", 12)
    ).pack()

for index, (name, description) in enumerate(apps):
    x = 260 + (index % 2) * 330
    y = 390 + (index // 2) * 110

    canvas.create_rectangle(
        x-140, y-40, x+140, y+40,
        fill="#171044",
        outline="#00cfff",
        width=2
    )

    canvas.create_text(
        x, y-10,
        text=name,
        fill="#00eaff",
        font=("Arial", 15, "bold")
    )

    canvas.create_text(
        x, y+15,
        text=description,
        fill="white",
        font=("Arial", 9)
    )

    canvas.tag_bind(
        canvas.find_all()[-2],
        "<Button-1>",
        lambda event, n=name: open_app(n)
    )

    canvas.tag_bind(
        canvas.find_all()[-1],
        "<Button-1>",
        lambda event, n=name: open_app(n)
    )

canvas.create_text(
    500, 650,
    text="POWERED BY THE ULVIS ECOSYSTEM",
    fill="#8888bb",
    font=("Arial", 10)
)

root.mainloop()
