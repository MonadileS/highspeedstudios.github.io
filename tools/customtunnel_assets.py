"""Build web assets for the CustomTunnel VPN pages."""
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

SRC_ICON = r"C:\Users\PC\desktop\Custom HTTP\CustomTunnel\store\play-store-icon-512.png"
SITE_ASSETS = r"C:\Users\PC\desktop\highspeedstudios\assets"
OUT = os.path.join(SITE_ASSETS, "customtunnel")
os.makedirs(OUT, exist_ok=True)

# ---- icon ------------------------------------------------------------------
icon = Image.open(SRC_ICON).convert("RGBA")
icon.save(os.path.join(OUT, "icon-512.png"), optimize=True)
icon.resize((192, 192), Image.LANCZOS).save(os.path.join(OUT, "icon-192.png"), optimize=True)
# keep the old site-wide path pointing at the new mark
icon.resize((192, 192), Image.LANCZOS).save(os.path.join(SITE_ASSETS, "custom_tunnel_icon.png"), optimize=True)
print("icon", icon.size)

# ---- Open Graph card 1200 x 630 -------------------------------------------
W, H = 1200, 630
BG = (17, 17, 17)
og = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(og)

# subtle mint glow on the right
glow = Image.new("L", (W, H), 0)
gd = ImageDraw.Draw(glow)
for i in range(10):
    r = 430 - i * 36
    gd.ellipse((W - 190 - r, H // 2 - r, W - 190 + r, H // 2 + r), fill=6 + i * 4)
og = Image.composite(Image.new("RGB", (W, H), (20, 120, 84)), og, glow)
d = ImageDraw.Draw(og)

# app icon, rounded like a launcher mask
ic = icon.resize((270, 270), Image.LANCZOS)
mask = Image.new("L", (270, 270), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, 269, 269), radius=60, fill=255)
og.paste(ic, (92, 180), mask)

bold = r"C:\Windows\Fonts\segoeuib.ttf"
semi = r"C:\Windows\Fonts\seguisb.ttf"
reg = r"C:\Windows\Fonts\segoeui.ttf"
f_title = ImageFont.truetype(bold, 88)
f_sub = ImageFont.truetype(semi, 36)
f_line = ImageFont.truetype(reg, 27)
f_tag = ImageFont.truetype(semi, 26)

MINT = (32, 241, 163)
INK = (243, 246, 251)
MUTED = (168, 180, 201)
DIM = (120, 132, 150)

d.text((92, 92), "HIGHSPEEDSTUDIOS", font=f_tag, fill=MINT)
d.text((410, 184), "CustomTunnel VPN", font=f_title, fill=INK)
d.text((414, 306), "9-protocol VPN client for Android", font=f_sub, fill=MUTED)
d.text((414, 366), "SSH · VLESS · WireGuard · Hysteria 2 · SlowDNS", font=f_line, fill=DIM)
d.text((92, 520), "highspeedstudios.space/customtunnel", font=f_line, fill=DIM)
og.save(os.path.join(OUT, "og.png"), optimize=True)
print("og", og.size, round(os.path.getsize(os.path.join(OUT, "og.png")) / 1024), "KB")
