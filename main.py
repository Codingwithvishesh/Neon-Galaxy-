"""
Neon Galaxy Animation -> saves ONE vertical video (neon_galaxy.mp4) in this same folder
Run:  python main.py
Needs: pip install numpy matplotlib imageio imageio-ffmpeg   (imageio-ffmpeg brings its own ffmpeg)
"""
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

try:
    import imageio.v2 as imageio
    import imageio_ffmpeg  # noqa: F401  (only to check that the ffmpeg package is installed)
except ImportError:
    sys.exit("Some packages are missing. Run:  pip install numpy matplotlib imageio imageio-ffmpeg")

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:                      # IDLE / Jupyter / interactive window have no __file__
    HERE = os.getcwd()

# ---------- Settings ----------
FPS = 30
SECONDS = 15
FRAMES = FPS * SECONDS
N = 2200            # stars of the galaxy
ARMS = 5
rng = np.random.default_rng(11)

X_LIM, Y_LIM = 12, 12 * 16 / 9      # 9:16 vertical frame
TILT = 0.9                          # 1 = galaxy seen from above

# ---------- Galaxy data ----------
r = rng.random(N) ** 0.7 * 10                      # radius
arm = rng.integers(0, ARMS, N)
theta0 = arm * (2 * np.pi / ARMS) + r * 0.55 + rng.normal(0, 0.18, N)
speed = 1.6 / (r + 1.5)                            # fast inside, slow outside
sizes0 = rng.uniform(4, 40, N)
phase = rng.uniform(0, 2 * np.pi, N)

NBG = 600
bg_stars = np.c_[rng.uniform(-X_LIM - 2, X_LIM + 2, NBG), rng.uniform(-Y_LIM - 2, Y_LIM + 2, NBG)]
bg_phase = rng.uniform(0, 2 * np.pi, NBG)

# ---------- Figure (6.75 x 12 inch at 160 dpi = 1080 x 1920) ----------
fig = plt.figure(figsize=(6.75, 12), dpi=160, facecolor="#05030f")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_facecolor("#05030f")
ax.set_xlim(-X_LIM, X_LIM)
ax.set_ylim(-Y_LIM, Y_LIM)
ax.axis("off")

bg = ax.scatter(bg_stars[:, 0], bg_stars[:, 1], s=3, c="white", alpha=0.5)
glow = ax.scatter([], [], s=1, c=[], cmap="cool", alpha=0.12)   # soft glow layer
stars = ax.scatter([], [], s=1, c=[], cmap="plasma", vmin=0, vmax=10)
core = ax.scatter([0], [0], s=1500, c="#ffd9a0", alpha=0.25)
core2 = ax.scatter([0], [0], s=300, c="#ffffff", alpha=0.8)
rings = [ax.plot([], [], lw=1.5, color="#7df9ff", alpha=0)[0] for _ in range(3)]
title = ax.text(0, 15.5, "N E O N   G A L A X Y", color="white", ha="center", va="center",
                fontsize=19, alpha=0.0, family="monospace", weight="bold")

tt = np.linspace(0, 2 * np.pi, 200)


def update(f):
    t = f / FPS
    ang = theta0 + speed * t * 2.2
    # slight tilt + slow rocking
    x = r * np.cos(ang)
    y = r * np.sin(ang) * TILT
    rot = 0.25 * np.sin(t * 0.4)
    xr = x * np.cos(rot) - y * np.sin(rot)
    yr = x * np.sin(rot) + y * np.cos(rot)
    pts = np.c_[xr, yr]

    twinkle = 0.6 + 0.4 * np.sin(t * 3 + phase)
    stars.set_offsets(pts)
    stars.set_sizes(sizes0 * twinkle * 0.6)
    stars.set_array(10 - r + 2 * np.sin(t + phase))

    glow.set_offsets(pts)
    glow.set_sizes(sizes0 * 6)
    glow.set_array(r)

    # background twinkle
    bg.set_alpha(0.35 + 0.25 * np.sin(t * 2))
    bg.set_sizes(2 + 3 * (0.5 + 0.5 * np.sin(t * 2.5 + bg_phase)))

    # core pulse
    pulse = 1 + 0.25 * np.sin(t * 3)
    core.set_sizes([1500 * pulse])
    core2.set_sizes([300 * pulse])

    # expanding rings
    for i, ln in enumerate(rings):
        p = ((t * 0.25) + i / 3) % 1
        rad = p * 12
        ln.set_data(rad * np.cos(tt), rad * np.sin(tt) * TILT)
        ln.set_alpha((1 - p) * 0.5)

    # title fade in / out
    a = min(1, t / 2) * min(1, (SECONDS - t) / 2)
    title.set_alpha(max(0, a))


# ---------- Render every frame and write it straight into one mp4 ----------
out = os.path.join(HERE, "neon_galaxy.mp4")
writer = imageio.get_writer(out, fps=FPS, codec="libx264", quality=8,
                            macro_block_size=1, pixelformat="yuv420p",
                            ffmpeg_params=["-movflags", "+faststart"])
try:
    for f in range(FRAMES):
        update(f)
        fig.canvas.draw()
        frame = np.asarray(fig.canvas.buffer_rgba())[:, :, :3]
        writer.append_data(np.ascontiguousarray(frame))
        if f % 15 == 0 or f == FRAMES - 1:
            print(f"Rendering frame {f + 1}/{FRAMES}", flush=True)
finally:
    writer.close()

print("Done ->", out)
