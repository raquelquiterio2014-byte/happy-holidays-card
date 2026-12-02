# Happy Holidays Card

Animated holiday greeting by Raquel Cruz, originally created on November 20, 2026.

A spiral tree of lights, pulsing golden star and falling snow accompany an English Christmas and New Year greeting for 2027.

## Run the original card

```sh
python christmas_card.py
```

Requires Python 3.10+ with Tkinter. Windows Python installers include Tkinter; some Linux installations require python3-tk.

## Render a video

Install Pillow and FFmpeg with libx264, then run:

```sh
python -m pip install -r requirements.txt
python render_full_video.py
```

The renderer uses DejaVu fonts at `/usr/share/fonts/truetype/dejavu/`. Adjust `FONTS` on other systems.

The rendering schedule was adjusted from the recovered revised source to match the final 45-second presentation: 15 seconds of code and 30 seconds of the card. The recovered original notes are preserved in README.txt. The archived final video was created previously and is included for reference; it has not been regenerated here.

Output: 1080 × 1350, 15 fps, H.264 MP4, no audio.

Copyright © 2026 Raquel Cruz. All rights reserved.
