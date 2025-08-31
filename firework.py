import tkinter as tk
import random
import math

WIDTH, HEIGHT = 800, 600

root = tk.Tk()
root.title("Mouse Fireworks")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()


def draw_firework(x: int, y: int) -> None:
    """Draw a simple random firework at (x, y)."""
    colors = [
        "red",
        "blue",
        "yellow",
        "green",
        "purple",
        "orange",
        "white",
        "pink",
        "cyan",
    ]
    tag = f"fw{random.randint(0, 1_000_000)}"
    for _ in range(15):
        angle = random.uniform(0, 2 * math.pi)
        length = random.uniform(10, 50)
        dx = math.cos(angle) * length
        dy = math.sin(angle) * length
        color = random.choice(colors)
        canvas.create_line(x, y, x + dx, y + dy, fill=color, tags=tag, width=2)
    # Remove the firework shortly after it appears
    canvas.after(500, lambda: canvas.delete(tag))


def on_motion(event: tk.Event) -> None:
    """Callback that fires when the mouse moves."""
    draw_firework(event.x, event.y)


canvas.bind("<Motion>", on_motion)

root.mainloop()
