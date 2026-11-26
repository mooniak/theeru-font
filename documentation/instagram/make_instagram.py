"""Builds the Theeru Instagram carousel (5 PNGs) and weight animation (MP4).
Run from anywhere:  python3 documentation/instagram/make_instagram.py
Needs Pillow with raqm (Sinhala shaping) and ffmpeg on PATH."""
import math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
FONT = str(ROOT / "fonts/variable/TheeruDEV[wght].ttf")
LATIN = "/System/Library/Fonts/Helvetica.ttc"
W, H = 1080, 1350
INK, PAPER, YEL = (10, 10, 10), (255, 255, 255), (255, 212, 0)

def theeru(size, wght=400):
    f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    f.set_variation_by_axes([wght]); return f
def latin(size, idx=0):
    return ImageFont.truetype(LATIN, size, index=idx)

def center(d, text, font, y, fill, cx=W // 2, anchor="mm"):
    d.text((cx, y), text, font=font, fill=fill, anchor=anchor)

def chrome(d, n, fg, label="Theeru · Sinhala comic font"):
    d.text((80, 90), label, font=latin(30), fill=fg, anchor="lm")
    d.text((W - 80, 90), f"{n}/5", font=latin(30), fill=fg, anchor="rm")
    d.line((80, 130, W - 80, 130), fill=fg, width=3)

def slide1():
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    chrome(d, 1, PAPER)
    center(d, "තීරු", theeru(560, 700), 640, YEL)
    center(d, "Theeru", latin(110, 1), 1010, PAPER)
    center(d, "A new open-source Sinhala font for comics", latin(38), 1100, PAPER)
    d.text((W // 2, 1250), "swipe >", font=latin(32), fill=YEL, anchor="mm")
    return im

def bubble(d, box, tail, text, font, fill=PAPER):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=(y1 - y0) // 2, fill=fill, outline=INK, width=8)
    tx, ty, tx2, ty2, tx3, ty3 = tail
    d.polygon([(tx, ty), (tx2, ty2), (tx3, ty3)], fill=fill)
    d.line([(tx, ty), (tx3, ty3), (tx2, ty2)], fill=INK, width=8, joint="curve")
    # cover the outline where the tail joins the bubble
    d.line([(tx, ty), (tx2, ty2)], fill=fill, width=10)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2 - 6), text, font=font, fill=INK, anchor="mm")

def slide2():
    im = Image.new("RGB", (W, H), YEL); d = ImageDraw.Draw(im)
    for yy in range(160, H, 46):       # halftone dots
        for xx in range(40 + (yy // 46 % 2) * 23, W, 46):
            d.ellipse((xx - 5, yy - 5, xx + 5, yy + 5), fill=(240, 190, 0))
    chrome(d, 2, INK)
    bubble(d, (60, 240, 960, 580), (220, 576, 360, 576, 190, 700),
           "ඔයාට මේක\nකියවන්න පුළුවන්ද?", theeru(84, 400))
    bubble(d, (180, 800, 1020, 1050), (800, 1046, 900, 1046, 880, 1160),
           "ඔව්! තීරු අකුරෙන්!", theeru(80, 700))
    center(d, "Made for speech bubbles, captions & sound effects.", latin(34), 1250, INK)
    return im

def slide3():
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    chrome(d, 3, PAPER)
    rows = [("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700)]
    y = 300
    for name, w in rows:
        d.text((80, y - 90), f"{name}  ·  wght {w}", font=latin(28), fill=YEL, anchor="lm")
        d.text((80, y + 20), "අකුරු මුහුණත", font=theeru(150, w), fill=PAPER, anchor="lm")
        y += 250
    center(d, "One variable font, four weights", latin(34), 1275, PAPER)
    return im

def slide4():
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    chrome(d, 4, PAPER, "In the wild")
    c = Image.open(ROOT / "documentation/comic-2-akila-weerasinghe.jpg").convert("RGB")
    c = c.resize((880, 1100), Image.LANCZOS)
    im.paste(c, ((W - 880) // 2, 170))
    d.text((W // 2, 1315), "Comic by Akila Weerasinghe, lettered in Theeru", font=latin(28), fill=PAPER, anchor="mm")
    return im

def slide5():
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    chrome(d, 5, PAPER)
    lines = ["අආඇඈඉඊඋඌඑඔ", "කඛගඝචජටඩතද", "නපබභමයරලවස", "හළ  0123456789"]
    for i, t in enumerate(lines):
        center(d, t, theeru(92, 400), 260 + i * 130, PAPER)
    center(d, "Free & open source", latin(76, 1), 880, YEL)
    center(d, "SIL Open Font License 1.1", latin(36), 955, PAPER)
    d.rounded_rectangle((120, 1040, W - 120, 1150), radius=55, outline=YEL, width=5)
    center(d, "github.com/mooniak/theeru-font", latin(42), 1095, PAPER)
    center(d, "Designed by Kosala Senevirathne · Mooniak", latin(30), 1240, PAPER)
    return im

def video():
    fps, secs = 30, 6
    n = fps * secs
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "16", "-movflags", "+faststart", str(OUT / "theeru-weights.mp4")], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / n
        k = 0.5 - 0.5 * math.cos(2 * math.pi * t)      # 0 -> 1 -> 0, seamless loop
        w = 400 + 300 * k
        im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
        chrome(d, 0, PAPER, "Theeru · Variable weight")
        d.rectangle((W - 300, 70, W - 80, 110), fill=INK)
        d.text((W - 80, 90), "400 to 700", font=latin(30), fill=PAPER, anchor="rm")
        d.text((W // 2, 480), "තීරු", font=theeru(480, w), fill=YEL, anchor="mm")
        d.text((W // 2, 900), "අකුරු මුහුණත", font=theeru(130, w), fill=PAPER, anchor="mm")
        # weight slider
        x0, x1, y = 140, W - 140, 1120
        d.line((x0, y, x1, y), fill=(90, 90, 90), width=6)
        d.line((x0, y, x0 + (x1 - x0) * k, y), fill=YEL, width=6)
        kx = x0 + (x1 - x0) * k
        d.ellipse((kx - 22, y - 22, kx + 22, y + 22), fill=YEL)
        d.text((x0, y + 60), "Regular", font=latin(28), fill=PAPER, anchor="lm")
        d.text((x1, y + 60), "Bold", font=latin(28), fill=PAPER, anchor="rm")
        d.text((W // 2, 1250), f"wght {round(w)}", font=latin(44, 1), fill=PAPER, anchor="mm")
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    for i, f in enumerate([slide1, slide2, slide3, slide4, slide5], 1):
        f().save(OUT / f"theeru-instagram-{i}.png")
    video()
