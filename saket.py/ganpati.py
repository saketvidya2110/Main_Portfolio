import turtle
import math
import random
import time

# ============================================================
# GANPATI BAPPA - 3D STYLE ANIMATION
# Python Turtle
# ============================================================

screen = turtle.Screen()
screen.setup(1000, 750)
screen.bgcolor("#080B18")
screen.title("3D Ganpati Bappa Morya")
screen.tracer(0)

# Separate turtles for better layering
ganpati = turtle.Turtle()
ganpati.speed(0)
ganpati.hideturtle()

effects = turtle.Turtle()
effects.speed(0)
effects.hideturtle()

text = turtle.Turtle()
text.speed(0)
text.hideturtle()


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def circle(t, x, y, radius, color, outline=None, width=1):
    if outline is None:
        outline = color

    t.penup()
    t.goto(x, y - radius)
    t.setheading(0)

    t.color(outline)
    t.fillcolor(color)
    t.pensize(width)

    t.begin_fill()
    t.pendown()
    t.circle(radius)
    t.end_fill()
    t.penup()


def ellipse(t, x, y, rx, ry, color, outline=None, width=1):
    if outline is None:
        outline = color

    t.penup()
    t.goto(x + rx, y)
    t.setheading(90)

    t.color(outline)
    t.fillcolor(color)
    t.pensize(width)

    t.begin_fill()
    t.pendown()

    t.circle(rx, 90)
    t.circle(ry, 90)
    t.circle(rx, 90)
    t.circle(ry, 90)

    t.end_fill()
    t.penup()


def polygon(t, points, color, outline=None, width=1):
    if outline is None:
        outline = color

    t.penup()
    t.goto(points[0])

    t.color(outline)
    t.fillcolor(color)
    t.pensize(width)

    t.begin_fill()
    t.pendown()

    for point in points[1:]:
        t.goto(point)

    t.goto(points[0])

    t.end_fill()
    t.penup()


def line(t, points, width=2, color="black"):
    t.penup()
    t.goto(points[0])

    t.color(color)
    t.pensize(width)

    t.pendown()

    for point in points[1:]:
        t.goto(point)

    t.penup()


# ============================================================
# 3D SHADED ELLIPSE
# ============================================================

def shaded_body(x, y, rx, ry):

    # Dark shadow behind the object
    ellipse(
        ganpati,
        x + 10,
        y - 10,
        rx,
        ry,
        "#743B25",
        "#402015"
    )

    # Main surface
    ellipse(
        ganpati,
        x,
        y,
        rx,
        ry,
        "#D9854B",
        "#63351F",
        2
    )

    # Light reflection
    ellipse(
        ganpati,
        x - rx * 0.25,
        y + ry * 0.25,
        rx * 0.40,
        ry * 0.32,
        "#F2B078"
    )

    # Small shiny highlight
    circle(
        ganpati,
        x - rx * 0.35,
        y + ry * 0.35,
        max(3, int(rx * 0.07)),
        "#FFD8AE"
    )


# ============================================================
# 3D AURA
# ============================================================

def draw_aura():

    effects.clear()

    # Multiple layers create depth
    for radius, color in [
        (285, "#0D1228"),
        (250, "#111735"),
        (215, "#161D40"),
        (180, "#1C234A"),
        (145, "#222951")
    ]:
        circle(
            effects,
            0,
            75,
            radius,
            color
        )


# ============================================================
# CROWN
# ============================================================

def draw_crown(x, y):

    # Dark back/depth
    polygon(
        ganpati,
        [
            (x - 65, y),
            (x - 45, y + 65),
            (x - 15, y + 35),
            (x, y + 85),
            (x + 18, y + 35),
            (x + 48, y + 65),
            (x + 65, y)
        ],
        "#8A5916",
        "#4C310C",
        2
    )

    # Golden front
    polygon(
        ganpati,
        [
            (x - 58, y + 5),
            (x - 38, y + 58),
            (x - 12, y + 32),
            (x, y + 75),
            (x + 14, y + 32),
            (x + 40, y + 58),
            (x + 58, y + 5)
        ],
        "#F2C43D",
        "#FFE78A",
        2
    )

    # Crown shine
    line(
        ganpati,
        [
            (x - 35, y + 20),
            (x - 23, y + 48),
            (x - 10, y + 32)
        ],
        4,
        "#FFF3A6"
    )

    # Crown jewel
    circle(
        ganpati,
        x,
        y + 65,
        9,
        "#C62828",
        "#FF9B9B",
        2
    )

    circle(
        ganpati,
        x - 3,
        y + 68,
        2,
        "#FFFFFF"
    )


# ============================================================
# NECKLACE
# ============================================================

def draw_necklace(x, y):

    # Back shadow
    for offset in [0, 12, 24]:

        ganpati.penup()
        ganpati.goto(x - 55, y - offset)

        ganpati.setheading(-58)
        ganpati.color("#765116")
        ganpati.pensize(6)

        ganpati.pendown()
        ganpati.circle(70, 116)
        ganpati.penup()

    # Golden front
    for offset in [0, 12, 24]:

        ganpati.penup()
        ganpati.goto(x - 55, y - offset)

        ganpati.setheading(-58)
        ganpati.color("#E5B83F")
        ganpati.pensize(3)

        ganpati.pendown()
        ganpati.circle(70, 116)
        ganpati.penup()

    # Beads
    for i in range(11):

        angle = math.radians(205 + i * 15)

        px = x + 62 * math.cos(angle)
        py = y + 34 * math.sin(angle)

        circle(
            ganpati,
            px,
            py,
            4,
            "#F7D35D",
            "#805B17",
            1
        )


# ============================================================
# FLOWER
# ============================================================

def draw_flower(x, y):

    petals = [
        (0, 12),
        (-10, 5),
        (10, 5),
        (-7, -6),
        (7, -6)
    ]

    for dx, dy in petals:

        circle(
            ganpati,
            x + dx,
            y + dy,
            9,
            "#D96C91",
            "#6F2945",
            1
        )

    circle(
        ganpati,
        x,
        y,
        5,
        "#F4C542"
    )


# ============================================================
# MODAK
# ============================================================

def draw_modak(x, y):

    # Shadow
    polygon(
        ganpati,
        [
            (x - 18, y),
            (x - 7, y + 28),
            (x, y + 40),
            (x + 8, y + 28),
            (x + 20, y),
            (x + 12, y - 15),
            (x - 10, y - 15)
        ],
        "#A96D26"
    )

    # Main modak
    polygon(
        ganpati,
        [
            (x - 15, y),
            (x - 6, y + 27),
            (x, y + 37),
            (x + 7, y + 27),
            (x + 17, y),
            (x + 9, y - 13),
            (x - 9, y - 13)
        ],
        "#EBC06A",
        "#80551B",
        2
    )

    # Modak highlight
    line(
        ganpati,
        [
            (x - 7, y + 3),
            (x, y + 25)
        ],
        3,
        "#FFF0AE"
    )


# ============================================================
# 3D ARM
# ============================================================

def draw_arm(points):

    # Deep shadow
    line(
        ganpati,
        points,
        28,
        "#743B24"
    )

    # Main arm
    line(
        ganpati,
        points,
        21,
        "#D9854B"
    )

    # Highlight
    highlight_points = [
        (x - 3, y + 3)
        for x, y in points
    ]

    line(
        ganpati,
        highlight_points,
        5,
        "#F2B078"
    )


# ============================================================
# GANPATI
# ============================================================

def draw_ganpati(float_y, rotation):

    ganpati.clear()

    x = math.sin(rotation) * 7
    y = 35 + float_y

    # --------------------------------------------------------
    # EARS
    # --------------------------------------------------------

    shaded_body(
        x - 100,
        y + 140,
        58,
        82
    )

    shaded_body(
        x + 100,
        y + 140,
        58,
        82
    )

    # Inner ears
    ellipse(
        ganpati,
        x - 100,
        y + 140,
        38,
        58,
        "#AE6038",
        "#63321F",
        2
    )

    ellipse(
        ganpati,
        x + 100,
        y + 140,
        38,
        58,
        "#AE6038",
        "#63321F",
        2
    )

    # Ear highlights
    line(
        ganpati,
        [
            (x - 120, y + 145),
            (x - 100, y + 185),
            (x - 75, y + 158)
        ],
        3,
        "#F4B27A"
    )

    line(
        ganpati,
        [
            (x + 120, y + 145),
            (x + 100, y + 185),
            (x + 75, y + 158)
        ],
        3,
        "#F4B27A"
    )

    # --------------------------------------------------------
    # BODY
    # --------------------------------------------------------

    shaded_body(
        x,
        y - 15,
        120,
        145
    )

    # Belly highlight
    ellipse(
        ganpati,
        x - 10,
        y + 10,
        72,
        82,
        "#EDA263",
        "#A95A31"
    )

    # --------------------------------------------------------
    # HEAD
    # --------------------------------------------------------

    shaded_body(
        x,
        y + 155,
        90,
        102
    )

    # --------------------------------------------------------
    # CROWN
    # --------------------------------------------------------

    draw_crown(
        x,
        y + 245
    )

    # --------------------------------------------------------
    # EYES
    # --------------------------------------------------------

    ellipse(
        ganpati,
        x - 32,
        y + 178,
        18,
        11,
        "#FFF8E8"
    )

    ellipse(
        ganpati,
        x + 32,
        y + 178,
        18,
        11,
        "#FFF8E8"
    )

    circle(
        ganpati,
        x - 29,
        y + 178,
        6,
        "#21150F"
    )

    circle(
        ganpati,
        x + 29,
        y + 178,
        6,
        "#21150F"
    )

    # Eye shine
    circle(
        ganpati,
        x - 31,
        y + 181,
        2,
        "white"
    )

    circle(
        ganpati,
        x + 27,
        y + 181,
        2,
        "white"
    )

    # --------------------------------------------------------
    # EYEBROWS
    # --------------------------------------------------------

    line(
        ganpati,
        [
            (x - 53, y + 202),
            (x - 27, y + 212)
        ],
        4,
        "#60331F"
    )

    line(
        ganpati,
        [
            (x + 27, y + 212),
            (x + 53, y + 202)
        ],
        4,
        "#60331F"
    )

    # --------------------------------------------------------
    # TILAK
    # --------------------------------------------------------

    line(
        ganpati,
        [
            (x, y + 228),
            (x, y + 202)
        ],
        5,
        "#B51F2D"
    )

    line(
        ganpati,
        [
            (x - 10, y + 214),
            (x, y + 202),
            (x + 10, y + 214)
        ],
        2,
        "#B51F2D"
    )

    # --------------------------------------------------------
    # TRUNK
    # --------------------------------------------------------

    trunk_move = math.sin(rotation * 1.5) * 12

    trunk_points = [
        (x - 10, y + 150),
        (x - 20, y + 112),
        (x - 18 + trunk_move, y + 78),
        (x + 7 + trunk_move, y + 50),
        (x + 28 + trunk_move, y + 60)
    ]

    # Shadow
    line(
        ganpati,
        trunk_points,
        28,
        "#7B4026"
    )

    # Main trunk
    line(
        ganpati,
        trunk_points,
        20,
        "#D9854B"
    )

    # Highlight
    line(
        ganpati,
        trunk_points[:3],
        5,
        "#F3B27B"
    )

    # --------------------------------------------------------
    # FOUR ARMS
    # --------------------------------------------------------

    draw_arm([
        (x - 72, y + 70),
        (x - 110, y + 108),
        (x - 138, y + 158)
    ])

    draw_arm([
        (x + 72, y + 70),
        (x + 110, y + 108),
        (x + 138, y + 158)
    ])

    draw_arm([
        (x - 82, y + 20),
        (x - 118, y - 5),
        (x - 138, y - 35)
    ])

    draw_arm([
        (x + 82, y + 20),
        (x + 118, y - 5),
        (x + 138, y - 35)
    ])

    # --------------------------------------------------------
    # HANDS
    # --------------------------------------------------------

    hands = [
        (x - 138, y + 158),
        (x + 138, y + 158),
        (x - 138, y - 35),
        (x + 138, y - 35)
    ]

    for hx, hy in hands:

        shaded_body(
            hx,
            hy,
            18,
            21
        )

    # Flowers
    draw_flower(
        x - 148,
        y + 182
    )

    draw_flower(
        x + 148,
        y + 182
    )

    # Modak
    draw_modak(
        x + 142,
        y - 18
    )

    # --------------------------------------------------------
    # DHOTI
    # --------------------------------------------------------

    polygon(
        ganpati,
        [
            (x - 108, y - 30),
            (x - 55, y - 55),
            (x, y - 30),
            (x + 55, y - 55),
            (x + 108, y - 30),
            (x + 76, y - 125),
            (x, y - 105),
            (x - 76, y - 125)
        ],
        "#D4A62A",
        "#745810",
        2
    )

    # Dhoti highlights
    line(
        ganpati,
        [
            (x - 72, y - 48),
            (x - 45, y - 95)
        ],
        4,
        "#FFE58B"
    )

    line(
        ganpati,
        [
            (x - 20, y - 42),
            (x, y - 98)
        ],
        4,
        "#FFE58B"
    )

    line(
        ganpati,
        [
            (x + 30, y - 45),
            (x + 55, y - 95)
        ],
        4,
        "#FFE58B"
    )

    # --------------------------------------------------------
    # FEET
    # --------------------------------------------------------

    shaded_body(
        x - 65,
        y - 125,
        62,
        28
    )

    shaded_body(
        x + 65,
        y - 125,
        62,
        28
    )

    # Toes
    for side in [-1, 1]:

        for i in range(4):

            circle(
                ganpati,
                x + side * (68 + i * 9),
                y - 138,
                5,
                "#D9854B",
                "#743B25",
                1
            )

    # --------------------------------------------------------
    # NECKLACE
    # --------------------------------------------------------

    draw_necklace(
        x,
        y + 128
    )

    # --------------------------------------------------------
    # 3D PLATFORM
    # --------------------------------------------------------

    ellipse(
        ganpati,
        0,
        -175,
        175,
        32,
        "#542718",
        "#28120B",
        2
    )

    ellipse(
        ganpati,
        0,
        -167,
        155,
        24,
        "#C99725",
        "#765A14",
        2
    )


# ============================================================
# FLOATING PARTICLES
# ============================================================

particles = []

for i in range(70):

    particles.append([
        random.randint(-470, 470),
        random.randint(-350, 350),
        random.uniform(0.4, 1.5),
        random.uniform(0, 6.28)
    ])


def draw_particles():

    effects.clear()

    for particle in particles:

        particle[1] -= particle[2]

        particle[3] += 0.05

        if particle[1] < -370:

            particle[1] = 370
            particle[0] = random.randint(-470, 470)

        size = 2 + int(
            (math.sin(particle[3]) + 1) * 2
        )

        effects.penup()
        effects.goto(
            particle[0],
            particle[1]
        )

        effects.dot(
            size,
            "#E8C85A"
        )


# ============================================================
# TEXT
# ============================================================

def draw_text():

    text.clear()

    text.penup()
    text.goto(0, -330)

    text.color("#F5D76E")

    text.write(
        "GANPATI BAPPA MORYA",
        align="center",
        font=("Arial", 30, "bold")
    )


# ============================================================
# MAIN ANIMATION
# ============================================================

start_time = time.time()

while True:

    current_time = time.time() - start_time

    # Ganpati floating
    floating = math.sin(
        current_time * 1.8
    ) * 6

    # Small rotation/perspective movement
    rotation = math.sin(
        current_time * 1.2
    ) * 0.30

    # Draw everything
    draw_aura()

    draw_ganpati(
        floating,
        rotation
    )

    draw_particles()

    draw_text()

    screen.update()

    time.sleep(0.03)