import math
import time

WIDTH, HEIGHT = 1080, 1080
BACKGROUND = '#06101e'
GOLD = '#d9bb79'
CREAM = '#fff3d4'


def message(canvas, words, y, size, color=CREAM):
    canvas.create_text(
        540, y, text=words, fill=color,
        font=('Georgia', size), anchor='center'
    )


def draw_card(canvas, seconds):
    canvas.delete('all')
    canvas.create_rectangle(
        0, 0, WIDTH, HEIGHT, fill=BACKGROUND, width=0
    )
    canvas.create_rectangle(
        55, 55, 1025, 1025, fill='#091a29', width=0
    )
    canvas.create_rectangle(
        74, 74, 1006, 1006, outline=GOLD, width=2
    )
    message(canvas,
        'A SEASON OF LIGHT. A YEAR OF POSSIBILITY.',
        132, 21, GOLD
    )

    # A moving spiral of lights creates the tree.
    for index in range(170):
        progress = index / 169
        angle = progress * 39 + seconds * 0.7
        x = 540 + math.sin(angle) * progress * 175
        y = 225 + progress * 345
        radius = 2.3 + index % 3
        color = GOLD if index % 4 == 0 else '#5cbda3'
        canvas.create_oval(
            x-radius, y-radius, x+radius, y+radius,
            fill=color, width=0
        )

    # Ten alternating vertices form a five-point star.
    points = []
    for index in range(10):
        angle = index * math.pi / 5 - math.pi / 2
        pulse = 1 + 0.06 * math.sin(seconds * 2)
        radius = (23 if index % 2 == 0 else 10) * pulse
        points.extend([
            540 + math.cos(angle) * radius,
            202 + math.sin(angle) * radius
        ])
    canvas.create_polygon(points, fill=GOLD, width=0)

    # The English greeting and signature.
    message(canvas, 'Merry Christmas', 638, 65)
    message(canvas, '& Happy New Year', 714, 54)
    message(canvas, '2027', 808, 76, GOLD)
    message(canvas,
        'May your holidays be filled with peace and joy,',
        877, 25
    )
    message(canvas,
        'and your new year with meaningful possibilities.',
        916, 25
    )
    message(canvas,
        'Warm wishes, Raquel Cruz', 970, 25, GOLD
    )

    # Falling snow: each flake has its own speed.
    for index in range(75):
        drift = math.sin(seconds * 0.4 + index) * 14
        x = (index * 173.7 + drift) % WIDTH
        speed = 15 + index % 18
        y = (index * 97.3 + seconds * speed) % HEIGHT
        radius = 1 + index % 3
        canvas.create_oval(
            x-radius, y-radius, x+radius, y+radius,
            fill='#718291', width=0
        )


def main():
    import tkinter as tk

    window = tk.Tk()
    window.title('Holiday Wishes - Raquel Cruz')
    canvas = tk.Canvas(
        window, width=WIDTH, height=HEIGHT,
        highlightthickness=0, bg=BACKGROUND
    )
    canvas.pack()
    started = time.perf_counter()

    def animate():
        seconds = time.perf_counter() - started
        draw_card(canvas, seconds)
        window.after(33, animate)

    animate()
    window.mainloop()


if __name__ == '__main__':
    main()
