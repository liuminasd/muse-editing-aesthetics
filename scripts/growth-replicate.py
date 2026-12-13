#!/usr/bin/env python3
"""万物生长本地等价复刻：同图3层（下部/中部/全图）向上滑动错峰入场，卡点分层拼完整图。
配方（part7查证）：黑底、每层上滑0.3s ease-out、错峰1拍（120BPM=0.5s）、一组4拍换图。
"""
import os, subprocess, sys
from PIL import Image

W, H, FPS = 1280, 720, 24
BEAT, SLIDE, GROUP = 0.5, 0.3, 2.0
imgs = [Image.open(p).convert("RGB").resize((W, H)) for p in sys.argv[1:5]]
OUT, CONTACT = sys.argv[5], sys.argv[6]
# 层：(裁切上界, 入场拍序) 下部先长、中部、最后全图
LAYERS = [(480, 0), (240, 1), (0, 2)]

def ease_out(x):
    return 1 - (1 - x) ** 3

enc = subprocess.Popen(
    ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-an", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
     "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
     "-colorspace", "bt709", "-movflags", "+faststart", OUT + ".part.mp4"],
    stdin=subprocess.PIPE)

contact = []
total = int(GROUP * len(imgs) * FPS)
for f in range(total):
    t = f / FPS
    g = min(int(t // GROUP), len(imgs) - 1)
    lt = t - g * GROUP
    img = imgs[g]
    canvas = Image.new("RGB", (W, H), "black")
    for top, order in LAYERS:
        start = order * BEAT
        if lt < start:
            continue
        p = ease_out(min((lt - start) / SLIDE, 1.0))
        band = img.crop((0, top, W, H))
        # 从下方滑入：起始时整带下沉一个带高，ease-out归位；带下沿始终贴底
        dy = int((1 - p) * (H - top))
        canvas.paste(band, (0, top + dy))
    enc.stdin.write(canvas.tobytes())
    if f in (6, 18, 30, 42, 54, 90, 138, 186):
        contact.append(canvas.resize((426, 240)))
enc.stdin.close(); enc.wait()
os.replace(OUT + ".part.mp4", OUT)

sheet = Image.new("RGB", (426 * 4, 240 * 2), "white")
for i, im in enumerate(contact):
    sheet.paste(im, ((i % 4) * 426, (i // 4) * 240))
sheet.save(CONTACT, quality=90)
print("wrote", OUT, CONTACT)
