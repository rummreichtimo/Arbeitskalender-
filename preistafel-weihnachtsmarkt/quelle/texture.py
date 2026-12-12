import numpy as np
from PIL import Image, ImageFilter
W, H = 2480, 3508
rng = np.random.default_rng(1225)
base = np.array([31, 58, 46], dtype=np.float32)
cream = np.array([244, 237, 224], dtype=np.float32)

def blurred_noise(scale, radius):
    w, h = max(2, W // scale), max(2, H // scale)
    n = rng.standard_normal((h, w)).astype(np.float32)
    n = (n - n.min()) / (n.max() - n.min()) * 255
    im = Image.fromarray(n.astype(np.uint8)).resize((W, H), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(radius))
    a = np.asarray(im, dtype=np.float32) / 255.0
    return (a - a.mean()) / (a.std() + 1e-6)

low = blurred_noise(64, 60)            # broad, cloudy mottling
mid = blurred_noise(16, 14)            # chalk-wipe haze
# directional streaks (wiped chalk): stretch noise horizontally
s = rng.standard_normal((H // 6, W // 90)).astype(np.float32)
s = (s - s.min()) / (s.max() - s.min()) * 255
streak = Image.fromarray(s.astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
streak = np.asarray(streak, dtype=np.float32) / 255.0
streak = (streak - streak.mean()) / (streak.std() + 1e-6)
streak = np.asarray(Image.fromarray(((streak-streak.min())/(streak.max()-streak.min())*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18)), dtype=np.float32); streak = (streak-streak.mean())/(streak.std()+1e-6)
grain = rng.standard_normal((H, W)).astype(np.float32)

# vignette: slightly darker towards edges
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dx = (xx - W / 2) / (W / 2); dy = (yy - H / 2) / (H / 2)
vig = np.clip(np.sqrt(dx**2 * 0.9 + dy**2 * 0.7), 0, 1.4)

# haze toward cream (chalk dust), kept very faint
haze = np.clip(0.010 + 0.007 * low + 0.006 * mid + 0.0025 * streak, 0, 0.04)
img = base[None, None, :] * (1 - haze[..., None]) + cream[None, None, :] * haze[..., None]
img = img * (1 - 0.10 * vig[..., None] ** 2)
img += (1.6 * grain)[..., None]
img = np.clip(img, 0, 255).astype(np.uint8)
Image.fromarray(img, "RGB").save("texture.jpg", quality=93, dpi=(300, 300))
print(img.reshape(-1,3).mean(0), img.reshape(-1,3).min(0), img.reshape(-1,3).max(0))
