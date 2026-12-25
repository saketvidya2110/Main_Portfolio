import turtle
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("❤️ Animated Heart ❤️")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

def draw_heart(size):
    pen.clear()
    pen.penup()
    pen.goto(0, -size / 2)
    pen.pendown()

    pen.color("red")
    pen.fillcolor("red")
    pen.begin_fill()

    pen.setheading(140)
    pen.forward(size)

    pen.circle(-size / 2, 200)
    pen.left(120)
    pen.circle(-size / 2, 200)

    pen.forward(size)
    pen.end_fill()

    pen.penup()
    pen.goto(0, -180)
    pen.color("white")
    pen.write(
        "Forever Best Friends ❤️",
        align="center",
        font=("Arial", 20, "bold")
    )

while True:
    for s in range(120, 145, 2):
        draw_heart(s)
        time.sleep(0.05)
    for s in range(145, 120, -2):
        draw_heart(s)
        time.sleep(0.05)