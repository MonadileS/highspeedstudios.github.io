"""Build web assets for the DeckView pages from the real app screenshots."""
import os
from PIL import Image, ImageDraw, ImageFont

SRC = r"C:\Users\PC\Desktop\deckview\store-screenshots"
OUT = r"C:\Users\PC\Desktop\highspeedstudios\assets\deckview"
os.makedirs(OUT, exist_ok=True)

# ---- screenshots: resize + webp -------------------------------------------
land = {
    "viewer-rail": ("07-viewer-slide-rail.png", 1200),
    "viewer-fullscreen": ("08-viewer-fullscreen.png", 1200),
    "viewer-zoom": ("09-viewer-zoom.png", 1200),
    "viewer-jump": ("10-viewer-slide-jump.png", 1200),
}
port = {
    "library": ("03-library-list.png", 540),
    "library-grid": ("04-library-grid.png", 540),
}
for name, (src, w) in {**land, **port}.items():
    im = Image.open(os.path.join(SRC, src)).convert("RGB")
    h = round(w * im.height / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    path = os.path.join(OUT, name + ".webp")
    im.save(path, "WEBP", quality=82, method=6)
    print(name, im.size, round(os.path.getsize(path) / 1024), "KB")

# ---- icon ------------------------------------------------------------------
icon = Image.open(os.path.join(SRC, "app-icon-512.png")).convert("RGBA")
icon.save(os.path.join(OUT, "icon-512.png"), optimize=True)
icon.resize((192, 192), Image.LANCZOS).save(os.path.join(OUT, "icon-192.png"), optimize=True)
print("icon", icon.size)

# ---- Open Graph card 1200 x 630 -------------------------------------------
W, H = 1200, 630
BG = (8, 14, 27)
og = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(og)

# subtle blue glow on the right
glow = Image.new("L", (W, H), 0)
gd = ImageDraw.Draw(glow)
for i in range(9):
    r = 420 - i * 34
    gd.ellipse((W - 210 - r, H // 2 - r, W - 210 + r, H // 2 + r), fill=10 + i * 5)
og = Image.composite(Image.new("RGB", (W, H), (37, 99, 235)), og, glow)
d = ImageDraw.Draw(og)

# app icon (rounded like the launcher mask)
ic = icon.resize((270, 270), Image.LANCZOS)
mask = Image.new("L", (270, 270), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, 269, 269), radius=60, fill=255)
og.paste(ic, (92, 180), mask)

bold = r"C:\Windows\Fonts\segoeuib.ttf"
semi = r"C:\Windows\Fonts\seguisb.ttf"
reg = r"C:\Windows\Fonts\segoeui.ttf"
f_title = ImageFont.truetype(bold, 104)
f_sub = ImageFont.truetype(semi, 38)
f_url = ImageFont.truetype(reg, 27)
f_tag = ImageFont.truetype(semi, 26)

d.text((410, 196), "DeckView", font=f_title, fill=(243, 246, 251))
d.text((414, 330), "PPTX viewer & presenter for Android", font=f_sub, fill=(168, 180, 201))
d.text((414, 392), "Open .pptx files offline. No account. No uploads.", font=f_url, fill=(140, 154, 177))
d.text((92, 92), "HIGHSPEEDSTUDIOS", font=f_tag, fill=(59, 130, 246))
d.text((92, 520), "highspeedstudios.space/deckview", font=f_url, fill=(93, 107, 133))
og.save(os.path.join(OUT, "og.png"), optimize=True)
print("og", og.size, round(os.path.getsize(os.path.join(OUT, "og.png")) / 1024), "KB")
