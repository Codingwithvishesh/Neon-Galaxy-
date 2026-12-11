# Neon Galaxy

A neon galaxy coded in Python. 2,200 twinkling stars spiral around a glowing core.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
numpy + matplotlib

## Setup
pip install numpy matplotlib imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## How it works
NumPy places 2,200 stars on 5 spiral arms and moves them at different speeds. Matplotlib draws the glow, the twinkling stars, the pulsing core and the expanding rings, then saves everything as one vertical video.

## Follow
Instagram: @codingwithvishesh

## Video (auto-saved)
Running `main.py` renders a 15-second vertical (1080x1920, 9:16) video named **neon_galaxy.mp4** in this same folder, ready for Instagram Reels.
No window opens. Rendering takes about 1 to 3 minutes, and the terminal shows the progress (`Rendering frame 1/450 ...`). `imageio-ffmpeg` brings its own ffmpeg, so you do not need to install ffmpeg separately.
The video is saved next to `main.py` even if you run it from IDLE, Jupyter or VS Code.

## Settings (top of main.py)
- `SECONDS`, `FPS`: length and smoothness of the video
- `N`: number of stars, `ARMS`: number of spiral arms
- `TILT`: 1 = galaxy seen from above, smaller = more tilted
