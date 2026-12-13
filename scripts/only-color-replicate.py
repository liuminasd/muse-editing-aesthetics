#!/usr/bin/env python3
"""复刻剪映「我是你世界唯一的色彩」三特效叠加（本地等价实现，非剪映原特效）。

教程参数（枕星瑶学剪辑，抖音图文笔记 7718241642549471418）：
  变彩色：变化速度 45
  彩色像素：模糊 15 / 氛围 100 / 速度 30 / 颜色 72 / 数量 69
  光谱扫描：强度 11 / 发光 42 / 速度 49 / 音量 0
本地映射：
  变彩色 -> 灰度底 + 颜色按椭圆前锋与原图饱和度逐步长出，边缘保留灰度
  彩色像素 -> 16px 方块采样原图颜色、高饱和/亮部更密、闪烁 + 高斯辉光
  光谱扫描 -> 细密点阵 + 随变色前锋推进的扫描光晕（无声，对应音量 0）
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

W = int(os.environ.get("OC_W", "1280")); H = int(os.environ.get("OC_H", "720")); FPS = int(os.environ.get("OC_FPS", "24")); DUR = 3.0
if sys.argv[1] == "--single":  # --single 输入 起始秒 输出 抽帧图
    SEGMENTS = [("single", sys.argv[2], float(sys.argv[3]))]
    OUT, CONTACT = sys.argv[4], sys.argv[5]
else:
    SEGMENTS = [
        ("shot1-sand-sunset", sys.argv[1], 1.0),
        ("shot3-volunteer-boy", sys.argv[2], 2.0),
        ("shot5-night-star", sys.argv[3], 2.0),
    ]
    OUT = sys.argv[4]
    CONTACT = sys.argv[5]

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
xn, yn = xx / W, yy / H
dist = np.sqrt(((xn - 0.5) / 0.62) ** 2 + ((yn - 0.5) / 0.62) ** 2)

# 点阵蒙版（光谱扫描）
dot = (((xx % 12) - 6) ** 2 + ((yy % 12) - 6) ** 2 < 5.0).astype(np.float32)
# 方块蒙版（彩色像素）：16px 格内中心 10px
tile = np.zeros((16, 16), np.float32); tile[3:13, 3:13] = 1.0
tile_mask = np.tile(tile, (H // 16, W // 16))

rng = np.random.default_rng(20261212)
block_rand = rng.random((H // 16, W // 16)).astype(np.float32)
block_phase = (rng.random((H // 16, W // 16)) * 2 * np.pi).astype(np.float32)
byy, bxx = np.mgrid[0:H // 16, 0:W // 16].astype(np.float32)
block_dist = np.sqrt((((bxx + .5) * 16 / W - .5) / .62) ** 2 +
                     (((byy + .5) * 16 / H - .5) / .62) ** 2)

def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def process(frame, tn, t):
    orig = frame.astype(np.float32) / 255.0
    lum = (orig @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]
    sat = (orig.max(2) - orig.min(2))[..., None]
    boosted = np.clip(lum + (orig - lum) * 1.38, 0, 1)          # 颜色 72 -> 高饱和
    gray = np.clip(lum * np.array([0.97, 0.99, 1.03], np.float32), 0, 1)

    p = smoothstep(0.03, 0.88, tn)                                # 变化速度 45
    front = 0.10 + 0.88 * p
    radial = 1 - smoothstep(front - 0.38, front + 0.12, dist)
    reveal = radial[..., None] * (0.30 + 0.70 * smoothstep(0.04, 0.42, sat)) * p
    img = gray * (1 - reveal) + boosted * reveal

    # 彩色像素：块平均色，饱和/亮部更密（数量 69 / 氛围 100）
    blocks = orig.reshape(H // 16, 16, W // 16, 16, 3).mean(axis=(1, 3))
    blum = blocks @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    bsat = blocks.max(2) - blocks.min(2)
    selected = block_rand < (0.02 + 0.34 * bsat + 0.16 * blum)
    twinkle = 0.45 + 0.55 * (0.5 + 0.5 * np.sin(2 * np.pi * 1.1 * t + block_phase))  # 速度 30
    appear = 1 - smoothstep(front - 0.25, front + 0.25, block_dist)
    envelope = 0.35 + 0.65 * np.sin(np.pi * min(tn * 1.12, 1.0))
    balpha = (selected * twinkle * appear * envelope * smoothstep(0.02, 0.2, tn)).astype(np.float32)
    bcol = np.clip(blum[..., None] + (blocks - blum[..., None]) * 2.1 + 0.10, 0, 1)
    pix = np.repeat(np.repeat(bcol * balpha[..., None], 16, 0), 16, 1)
    pix_mask = np.repeat(np.repeat(balpha, 16, 0), 16, 1) * tile_mask
    small = Image.fromarray((np.clip(pix, 0, 1) * 255).astype(np.uint8)).resize((W // 4, H // 4))
    glow = np.asarray(small.filter(ImageFilter.GaussianBlur(2)).resize((W, H))).astype(np.float32) / 255.0  # 模糊 15（降采样等价，提速）
    img = img + glow * 0.55                                       # 氛围辉光
    img = img * (1 - pix_mask[..., None] * 0.9) + np.repeat(
        np.repeat(bcol, 16, 0), 16, 1) * (pix_mask[..., None] * 0.9)

    # 光谱扫描：点阵 + 前锋光晕（强度 11 低、发光 42、速度 49）
    front_prox = np.exp(-((dist - front) ** 2) / 0.018)
    wave = 0.5 + 0.5 * np.sin(26 * dist - t * 7.5)
    dot_i = dot * (0.05 + 0.38 * front_prox + 0.13 * wave * radial) * envelope \
        * smoothstep(0.0, 0.15, tn)
    dot_col = 0.55 + 0.45 * boosted
    img = img + dot_i[..., None] * dot_col * 0.38
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)

enc = subprocess.Popen(
    ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-an", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
     "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
     "-colorspace", "bt709", "-movflags", "+faststart", OUT + ".part.mp4"],
    stdin=subprocess.PIPE)

contact = []
for name, path, start in SEGMENTS:
    dec = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(DUR), "-i", path,
         "-vf", f"scale={W}:{H},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE)
    n = int(FPS * DUR)
    for i in range(n):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        out = process(frame, i / (n - 1), i / FPS)
        enc.stdin.write(out.tobytes())
        if i in (5, 36, 68):
            contact.append(Image.fromarray(out).resize((426, 240)))
    dec.stdout.close(); dec.terminate(); dec.wait()
    print(name, "done")
enc.stdin.close(); enc.wait()
os.replace(OUT + ".part.mp4", OUT)  # 写完才落正式名，防半成品被当有效文件

sheet = Image.new("RGB", (426 * 3, 240 * 3), "white")
for idx, im in enumerate(contact):
    sheet.paste(im, ((idx % 3) * 426, (idx // 3) * 240))
sheet.save(CONTACT, quality=90)
print("wrote", OUT, CONTACT)
