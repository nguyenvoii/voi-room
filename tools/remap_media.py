"""Hue-remap the pink/blue/green of the original site's screen recording + phone screenshot to palette A."""
import numpy as np, imageio
from PIL import Image
def remap(rgb):
    hsv = np.array(Image.fromarray(rgb).convert("HSV")).astype(np.float32)
    h = hsv[..., 0] * 360 / 255; s = hsv[..., 1] / 255
    colored = s > 0.07
    pink = colored & ((h >= 300) | (h <= 14))      # 351 -> 216 (cornflower)
    blue = colored & (h >= 190) & (h < 262)        # 223 -> 255 (lavender)
    green = colored & (h >= 120) & (h < 180)       # 146 -> 158 (mint)
    h = np.where(pink, (h - 135) % 360, h); h = np.where(blue, h + 32, h); h = np.where(green, h + 12, h)
    hsv[..., 0] = np.clip(h * 255 / 360, 0, 255)
    return np.array(Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB"))
base = "C:/Users/Voi/my-room-site/_assets/"
img = Image.open(base + "images/room_sp.orig.webp").convert("RGB")
Image.fromarray(remap(np.array(img))).save(base + "images/room_sp.webp", quality=88)
r = imageio.get_reader(base + "videos/room_16-9.orig.mp4", format="ffmpeg")
w = imageio.get_writer(base + "videos/room_16-9.mp4", fps=60, codec="libx264", quality=None, pixelformat="yuv420p",
                       macro_block_size=1, ffmpeg_params=["-crf", "20", "-movflags", "+faststart"])
n = 0
for f in r: w.append_data(remap(f)); n += 1
w.close(); print("frames", n)
