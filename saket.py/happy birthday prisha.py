import tkinter as tk
import random

# ---------------------------
# Window
# ---------------------------
root = tk.Tk()
root.title("🎂 Happy Birthday Prisha Suman 🎂")
root.geometry("900x650")
root.configure(bg="#FFF5E1")

canvas = tk.Canvas(root, width=900, height=650, bg="#FFF5E1", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# ---------------------------
# Birthday Text
# ---------------------------
canvas.create_text(
    450,
    70,
    text="🎉 HAPPY BIRTHDAY 🎉",
    font=("Comic Sans MS", 30, "bold"),
    fill="deeppink"
)

canvas.create_text(
    450,
    130,
    text="🌸 Prisha Suman 🌸",
    font=("Comic Sans MS", 28, "bold"),
    fill="purple"
)

message = """
✨ Wishing you a day filled with
love, happiness, laughter,
and unforgettable memories.

May all your dreams come true!

🎂 Happy Birthday Prisha! 🎂
"""

canvas.create_text(
    450,
    250,
    text=message,
    font=("Arial", 18, "bold"),
    fill="darkblue"
)

# ---------------------------
# Hearts Animation
# ---------------------------
hearts = []

for i in range(40):
    x = random.randint(50, 850)
    y = random.randint(350, 650)
    size = random.randint(16, 28)

    heart = canvas.create_text(
        x,
        y,
        text="❤",
        font=("Arial", size),
        fill=random.choice([
            "red",
            "hot pink",
            "deeppink",
            "magenta",
            "tomato"
        ])
    )

    hearts.append(heart)


def animate():
    for heart in hearts:
        canvas.move(heart, 0, -3)

        x, y = canvas.coords(heart)

        if y < -20:
            canvas.coords(
                heart,
                random.randint(30, 870),
                680
            )

    root.after(60, animate)

animate()

# ---------------------------
# Balloons
# ---------------------------
colors = [
    "red",
    "blue",
    "green",
    "orange",
    "purple",
    "pink",
    "gold"
]

for i in range(8):
    x = 70 + i * 100

    canvas.create_oval(
        x,
        500,
        x + 45,
        560,
        fill=random.choice(colors),
        outline=""
    )

    canvas.create_line(
        x + 22,
        560,
        x + 22,
        620,
        width=2
    )

# ---------------------------
# Cake
# ---------------------------
canvas.create_rectangle(
    340,
    420,
    560,
    520,
    fill="pink",
    outline="brown",
    width=3
)

canvas.create_rectangle(
    360,
    390,
    540,
    420,
    fill="white",
    outline=""
)

# Candles
for i in range(5):
    x = 380 + i * 35

    canvas.create_rectangle(
        x,
        350,
        x + 10,
        390,
        fill="yellow"
    )

    canvas.create_oval(
        x - 2,
        338,
        x + 12,
        352,
        fill="orange",
        outline=""
    )

# Bottom Message
canvas.create_text(
    450,
    600,
    text="💖 Have an Amazing Birthday! 💖",
    font=("Comic Sans MS", 22, "bold"),
    fill="red"
)

root.mainloop()
