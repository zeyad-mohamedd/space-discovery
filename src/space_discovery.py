import argparse
import numpy as np
import matplotlib

parser = argparse.ArgumentParser(description="Animated rocket scene with moving stars and an orbiting moon.")
parser.add_argument("--save", metavar="FILE", help="render the animation to a GIF instead of opening a window")
parser.add_argument("--frames", type=int, default=360, help="number of frames (default 360)")
parser.add_argument("--interval", type=int, default=50, help="milliseconds per frame (default 50)")
parser.add_argument("--stars", type=int, default=200, help="number of stars (default 200)")
args = parser.parse_args()

if args.save:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Circle, Polygon, Rectangle

SIZE = 200


def build_scene(num_stars):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(0, SIZE)
    ax.set_ylim(0, SIZE)
    ax.set_facecolor("midnightblue")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Space Discovery")

    rng = np.random.default_rng(0)
    xs = rng.uniform(0, SIZE, num_stars)
    ys = rng.uniform(0, SIZE, num_stars)
    radii = rng.uniform(6, 40, num_stars) / 100
    stars = [Circle((x, y), r, facecolor="white", edgecolor="none") for x, y, r in zip(xs, ys, radii)]
    speeds = 0.5 + radii * 2.5
    for star in stars:
        ax.add_patch(star)

    earth = Circle((170, 170), 10, facecolor="dodgerblue", edgecolor="none")
    orbit = Circle((170, 170), 20, facecolor="none", edgecolor="darkgray", linewidth=1)
    moon = Circle((190, 170), 3, facecolor="white", edgecolor="none")
    for patch in (earth, orbit, moon):
        ax.add_patch(patch)

    ax.add_patch(Rectangle((88, 30), 24, 100, facecolor="silver", edgecolor="black", linewidth=2))
    ax.plot([88, 112], [84, 84], color="black", linewidth=2)
    ax.add_patch(Polygon([[88, 130], [112, 130], [100, 150]], closed=True, facecolor="red", edgecolor="black", linewidth=2))
    ax.add_patch(Polygon([[87.8, 60], [77.8, 30], [87.8, 30]], closed=True, facecolor="red", edgecolor="black", linewidth=2))
    ax.add_patch(Polygon([[112.5, 60], [122, 30], [112.5, 30]], closed=True, facecolor="red", edgecolor="black", linewidth=2))
    ax.add_patch(Circle((100, 110), 8, facecolor="lightskyblue", edgecolor="black", linewidth=2))

    flame_outer = Polygon([[100, 30], [85, -40], [115, -40]], facecolor="orange", edgecolor="none")
    flame_inner = Polygon([[100, 30], [90, -30], [110, -30]], facecolor="yellow", edgecolor="none")
    ax.add_patch(flame_outer)
    ax.add_patch(flame_inner)
    return fig, stars, speeds, earth, orbit, moon, flame_outer, flame_inner


def main():
    fig, stars, speeds, earth, orbit, moon, flame_outer, flame_inner = build_scene(args.stars)

    def animate(i):
        for star, speed in zip(stars, speeds):
            x, y = star.center
            star.center = (x, y - speed if y > 0 else SIZE)

        ex, ey = earth.center
        ey = ey - 0.5 if ey > 0 else SIZE
        earth.set_center((ex, ey))
        orbit.set_center((ex, ey))

        angle = np.radians(i * 2)
        moon.set_center((ex + 20 * np.cos(angle), ey + 20 * np.sin(angle)))

        flame_outer.set_xy([[100, 30], [85, -40 - i % 20], [115, -40 - i % 20]])
        flame_inner.set_xy([[100, 30], [90, -30 - i % 15], [110, -30 - i % 15]])

    anim = FuncAnimation(fig, animate, frames=args.frames, interval=args.interval, repeat=True)

    if args.save:
        anim.save(args.save, writer=PillowWriter(fps=1000 // args.interval))
        print("saved", args.save)
    else:
        plt.show()


if __name__ == "__main__":
    main()
