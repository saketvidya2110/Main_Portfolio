import tkinter as tk
import random

# Create window
root = tk.Tk()
root.title("A Special Question ❤️")
root.geometry("600x400")
root.configure(bg="#ffe6f2")

# Title
label = tk.Label(
    root,
    text="💖 Will You Be Mine? 💖",
    font=("Arial", 22, "bold"),
    bg="#ffe6f2",
    fg="red"
)
label.pack(pady=20)

# Message
msg = tk.Label(
    root,
    text="I Love You ❤️\nWill You Be My Girlfriend?",
    font=("Arial", 16),
    bg="#ffe6f2"
)
msg.pack(pady=20)

# Result Label
result = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="#ffe6f2",
    fg="green"
)
result.pack(pady=20)

# YES Button Function
def yes_clicked():
    result.config(text="❤️ YAY!! I Love You Too ❤️")

# NO Button Function
def move_button(event):
    x = random.randint(50, 500)
    y = random.randint(150, 330)
    no_btn.place(x=x, y=y)

# YES Button
yes_btn = tk.Button(
    root,
    text="YES ❤️",
    font=("Arial", 14, "bold"),
    bg="lightgreen",
    command=yes_clicked
)
yes_btn.place(x=180, y=300)

# NO Button
no_btn = tk.Button(
    root,
    text="NO 💔",
    font=("Arial", 14, "bold"),
    bg="tomato"
)
no_btn.place(x=330, y=300)

# Make NO button run away
no_btn.bind("<Enter>", move_button)

root.mainloop()
import tkinter as tk
import random

root = tk.Tk()
root.title("❤️ A Special Surprise ❤️")
root.geometry("800x600")
root.configure(bg="#FFD6E8")
root.resizable(False, False)

# -------------------------
# Title
# -------------------------
colors = ["red", "deeppink", "hotpink", "magenta", "purple"]

title = tk.Label(
    root,
    text="💖 I Have Something To Tell You 💖",
    font=("Comic Sans MS", 24, "bold"),
    bg="#FFD6E8"
)
title.pack(pady=20)

def animate_title():
    title.config(fg=random.choice(colors))
    root.after(300, animate_title)

animate_title()

# -------------------------
# Floating Hearts
# -------------------------
canvas = tk.Canvas(root, width=800, height=600,
                   bg="#FFD6E8", highlightthickness=0)
canvas.place(x=0, y=0)
canvas.lower()

hearts = []

for i in range(30):
    x = random.randint(20, 780)
    y = random.randint(100, 600)
    heart = canvas.create_text(
        x, y,
        text="❤",
        font=("Arial", random.randint(15, 30)),
        fill=random.choice(["red", "deeppink", "hotpink"])
    )
    hearts.append(heart)

def float_hearts():
    for heart in hearts:
        canvas.move(heart, 0, -2)
        x, y = canvas.coords(heart)
        if y < 0:
            canvas.coords(heart,
                          random.randint(20,780),
                          random.randint(600,650))
    root.after(50, float_hearts)

float_hearts()

# -------------------------
# Message
# -------------------------
message = tk.Label(
    root,
    text="From the day I met you...\nYou became very special to me ❤️",
    font=("Comic Sans MS", 18),
    bg="#FFD6E8",
    fg="#8B0000"
)
message.pack(pady=40)

result = tk.Label(
    root,
    text="",
    font=("Comic Sans MS", 20, "bold"),
    bg="#FFD6E8"
)
result.pack(pady=20)

# -------------------------
# Fireworks
# -------------------------
fireworks = []

def show_fireworks():
    for _ in range(80):
        x = random.randint(50,750)
        y = random.randint(50,500)
        star = canvas.create_text(
            x, y,
            text="✨",
            font=("Arial",20),
            fill=random.choice(
                ["yellow","white","gold","orange","pink"]
            )
        )
        fireworks.append(star)

    root.after(2500, clear_fireworks)

def clear_fireworks():
    for star in fireworks:
        canvas.delete(star)
    fireworks.clear()

# -------------------------
# YES Button
# -------------------------
def yes():
    result.config(
        text="❤️ I LOVE YOU TOO ❤️\nYou Made My Day!",
        fg="red"
    )
    show_fireworks()

# -------------------------
# NO Button
# -------------------------
def run_away(event):
    x = random.randint(50,700)
    y = random.randint(300,550)
    no_btn.place(x=x, y=y)

yes_btn = tk.Button(
    root,
    text="💖 YES 💖",
    font=("Arial",16,"bold"),
    bg="#7CFC00",
    width=10,
    command=yes
)
yes_btn.place(x=220,y=500)

no_btn = tk.Button(
    root,
    text="💔 NO 💔",
    font=("Arial",16,"bold"),
    bg="#FF6666",
    width=10
)
no_btn.place(x=450,y=500)

no_btn.bind("<Enter>", run_away)

root.mainloop()
import tkinter as tk
import random

root = tk.Tk()
root.title("Falling Roses 🌹")
root.geometry("800x600")
root.configure(bg="#ffe6f2")

canvas = tk.Canvas(root, width=800, height=600,
                   bg="#ffe6f2", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# List to store roses
roses = []

# Create roses
for i in range(35):
    x = random.randint(20, 780)
    y = random.randint(-600, 0)
    size = random.randint(18, 32)

    rose = canvas.create_text(
        x,
        y,
        text="🌹",
        font=("Segoe UI Emoji", size)
    )

    speed = random.randint(2, 6)
    roses.append([rose, speed])

# Animation
def animate_roses():
    for rose, speed in roses:
        canvas.move(rose, 0, speed)

        x, y = canvas.coords(rose)

        # Reset when rose reaches bottom
        if y > 620:
            canvas.coords(
                rose,
                random.randint(20, 780),
                random.randint(-200, -20)
            )

    root.after(30, animate_roses)

animate_roses()

root.mainloop()
