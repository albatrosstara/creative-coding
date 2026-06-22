import turtle
import math

# --- Setup ---
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Heart Shape")
screen.setup(width=600, height=600)
screen.tracer(0)

her = turtle.Turtle()
her.speed(0)
her.color("red")
her.fillcolor("red")
her.hideturtle()

# --- Perfect heart using parametric equations ---
def draw_heart(scale=15.0):
    her.clear()
    her.penup()

    points = []
    steps = 100
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        x = 16 * (math.sin(t) ** 3) * scale
        y = (13 * math.cos(t)
           -  5 * math.cos(2 * t)
           -  2 * math.cos(3 * t)
           -      math.cos(4 * t)) * scale
        points.append((x, y))

    her.goto(points[0])
    her.pendown()
    her.color("red")
    her.fillcolor("red")
    her.begin_fill()
    for (x, y) in points[1:]:
        her.goto(x, y)
    her.end_fill()
    her.penup()

# --- Heartbeat pulse pattern ---
def heartbeat():
    steps = []
    # First beat (strong)
    for i in range(12):
        steps.append(15.0 + 3.0 * math.sin(math.pi * i / 12))
    # Short dip
    for i in range(5):
        steps.append(15.0 - 0.5 * math.sin(math.pi * i / 5))
    # Second beat (softer)
    for i in range(10):
        steps.append(15.0 + 1.5 * math.sin(math.pi * i / 10))
    # Rest pause
    for i in range(25):
        steps.append(15.0)
    return steps

beat_frames = heartbeat()
frame = 0

def animate():
    global frame
    scale = beat_frames[frame % len(beat_frames)]
    draw_heart(scale)
    screen.update()
    frame += 1
    screen.ontimer(animate, 55)

# Draw immediately then start beating
draw_heart(15.0)
screen.update()
screen.ontimer(animate, 800)
turtle.done()