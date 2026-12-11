import colorsys
import math
import random
import turtle


WIDTH = 780
HEIGHT = 480
TILT = 0.42

random.seed(7)

screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.title("Neon Galaxy")
screen.bgcolor("#03030b")
screen.colormode(1.0)
screen.tracer(0, 0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()


def hsv(h, s=1.0, v=1.0):
    return colorsys.hsv_to_rgb(h % 1.0, s, v)


def place(x, y):
    y *= 0.55
    cosine = math.cos(TILT)
    sine = math.sin(TILT)
    t.goto(x * cosine - y * sine, x * sine + y * cosine)


def draw_dot(x, y, size, color):
    place(x, y)
    t.dot(size, color)


def draw_arc(x, y, radius, start, extent, color, width=1):
    place(x, y)
    t.setheading(start)
    t.pencolor(color)
    t.pensize(width)
    t.pendown()
    t.circle(radius, extent)
    t.penup()


def draw_background_stars(count=240):
    for _ in range(count):
        x = random.uniform(-WIDTH * 0.5 + 10, WIDTH * 0.5 - 10)
        y = random.uniform(-HEIGHT * 0.5 + 10, HEIGHT * 0.5 - 10)
        hue = random.choice((0.58, 0.62, 0.72, 0.82, 0.95))
        value = random.uniform(0.65, 1.0)
        size = random.choice((1, 1, 2, 2, 3))
        draw_dot(x, y, size, hsv(hue, 0.45, value))


def draw_nebula_cloud():
    for _ in range(560):
        arm = random.choice((0, 1, 2, 3))
        angle = random.uniform(0, math.tau)
        radius = random.uniform(8, 330)
        twist = arm * math.pi / 2 + radius * 0.018
        angle = angle * 0.12 + twist

        spread = random.gauss(0, 10 + radius * 0.035)
        x = math.cos(angle) * radius + math.cos(angle + math.pi / 2) * spread
        y = math.sin(angle) * radius + math.sin(angle + math.pi / 2) * spread

        if random.random() < 0.58:
            hue = random.uniform(0.78, 0.94)
        else:
            hue = random.uniform(0.48, 0.62)

        fade = max(0.18, 1.0 - radius / 400)
        draw_dot(x, y, random.choice((1, 1, 2, 3)), hsv(hue, 0.78, fade))


def draw_galaxy_arms():
    for arm in range(4):
        base_angle = arm * math.pi / 2
        for radius in range(18, 355, 3):
            angle = base_angle + radius * 0.018

            for lane in (-1, 1):
                spread = lane * random.uniform(2.0, 7.5)
                perpendicular = angle + math.pi / 2
                x = math.cos(angle) * radius + math.cos(perpendicular) * spread
                y = math.sin(angle) * radius + math.sin(perpendicular) * spread

                mix = radius / 355
                hue = 0.82 - mix * 0.30
                brightness = 1.0 - mix * 0.35
                draw_dot(x, y, random.choice((1, 2, 2, 3)), hsv(hue, 0.70, brightness))


def draw_glowing_core():
    core_rings = (
        (62, 0.20, 1.00),
        (48, 0.32, 1.00),
        (35, 0.48, 1.00),
        (24, 0.65, 1.00),
        (14, 0.82, 1.00),
        (7, 0.96, 1.00),
    )

    for radius, hue, brightness in core_rings:
        for _ in range(16):
            angle = random.uniform(0, math.tau)
            distance = random.uniform(0, radius)
            x = math.cos(angle) * distance
            y = math.sin(angle) * distance
            draw_dot(x, y, random.randint(2, 6), hsv(hue, 0.45, brightness))

    draw_dot(0, 0, 10, "#fff7ff")


def draw_orbit_rings():
    for radius, hue, angle in (
        (125, 0.90, 18),
        (190, 0.58, -12),
        (255, 0.78, 24),
        (310, 0.70, -20),
    ):
        draw_arc(0, 0, radius, angle, 145, hsv(hue, 0.85, 0.75), 1)
        draw_arc(0, 0, radius, angle + 180, 135, hsv(hue, 0.85, 0.45), 1)


def draw_featured_stars():
    stars = (
        (-300, 155, 5, "#88cfff"),
        (285, 168, 4, "#ff82d7"),
        (-245, -168, 4, "#a18cff"),
        (330, -125, 5, "#71fff2"),
        (95, 205, 3, "#ffffff"),
        (-160, 65, 3, "#ffffff"),
    )
    for x, y, size, color in stars:
        draw_dot(x, y, size * 2, color)
        draw_dot(x, y, size, "#ffffff")

        place(x, y)
        t.setheading(90)
        t.pencolor(color)
        t.pensize(1)
        t.pendown()
        t.forward(size * 2.5)
        t.backward(size * 5)
        t.penup()


draw_background_stars()
draw_nebula_cloud()
draw_galaxy_arms()
draw_orbit_rings()
draw_glowing_core()
draw_featured_stars()

screen.update()
turtle.done()
