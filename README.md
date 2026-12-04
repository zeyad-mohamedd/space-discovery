# 🚀 Space Discovery

A computer graphics course project: an animated space scene drawn in Python with Matplotlib. A rocket sits in the middle with a flickering flame while a star field scrolls past and a moon orbits a planet in the corner.

## 🎬 Demo

![Space Discovery](docs/space_discovery.gif)

This GIF was rendered from a real run of `src/space_discovery.py` (120 frames, 50 ms per frame).

## ✨ What is in the scene

- Rocket built from a rectangle, triangles and circles (body, nose, two fins, window)
- Two-layer flame whose length changes every frame
- 200 stars, each moving at a speed tied to its size so the field has depth
- A planet drifting down with a moon orbiting it on a thin ring
- Seeded random generator, so the star field is the same on every run

## 🧰 Options

| Flag | Meaning | Default |
|------|---------|---------|
| `--save FILE` | Render to a GIF instead of opening a window | off |
| `--frames N` | Number of frames | 360 |
| `--interval MS` | Milliseconds per frame | 50 |
| `--stars N` | Number of stars | 200 |

## ▶️ Run

```
pip install -r requirements.txt
python src/space_discovery.py
python src/space_discovery.py --save demo.gif --frames 120
```

## 🧠 Concepts used

- Matplotlib patches (`Circle`, `Rectangle`, `Polygon`) as 2D shapes
- Frame-by-frame animation with `FuncAnimation`
- Circular motion with sine and cosine for the moon
- Updating shape positions and vertices each frame

## 🧪 Status

The animation was run and the GIF above comes from that run. There are no automated tests.
