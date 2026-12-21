"""Рисует стартовый набор иконок 1024x1024 в assets/icons-src/<bundleid>.png.

Любую иконку можно заменить своим PNG с тем же именем - сборщик пака
(tools/build_iconpack.py) подхватит его без изменений.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets" / "icons-src"
OUT.mkdir(parents=True, exist_ok=True)

S = 1024
C = S / 2
WHITE = (255, 255, 255, 255)


def font(size):
    p = r"C:\Windows\Fonts\segoeuib.ttf"
    return ImageFont.truetype(p, size) if Path(p).exists() else ImageFont.load_default()


def squircle(d, color):
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.225), fill=color)


# ---------- глифы ----------
def g_safari(d):
    d.ellipse([C - 360, C - 360, C + 360, C + 360], outline=(0, 122, 255, 255), width=58)
    for i in range(8):
        a = i * math.pi / 4
        x0, y0 = C + math.cos(a) * 300, C + math.sin(a) * 300
        x1, y1 = C + math.cos(a) * 340, C + math.sin(a) * 340
        d.line([x0, y0, x1, y1], fill=(0, 122, 255, 255), width=18)
    d.polygon([(C, C - 260), (C + 60, C), (C, C + 60)], fill=(255, 59, 48, 255))
    d.polygon([(C, C + 260), (C - 60, C), (C, C - 60)], fill=(142, 142, 147, 255))


def g_messages(d):
    d.rounded_rectangle([170, 220, 854, 700], radius=190, fill=WHITE)
    d.polygon([(300, 660), (300, 830), (450, 660)], fill=WHITE)


def g_phone(d):
    d.rounded_rectangle([300, 150, 724, 874], radius=110, outline=WHITE, width=54)
    d.rounded_rectangle([430, 230, 594, 258], radius=14, fill=WHITE)
    d.rounded_rectangle([420, 790, 604, 810], radius=10, fill=WHITE)


def g_mail(d):
    d.rounded_rectangle([170, 290, 854, 734], radius=80, fill=WHITE)
    d.line([220, 340, C, 560, 804, 340], fill=(30, 111, 242, 255), width=46, joint="curve")


def g_photos(d):
    colors = [(255, 149, 0), (255, 204, 0), (52, 199, 89), (48, 176, 199),
              (10, 132, 255), (88, 86, 214), (175, 82, 222), (255, 45, 85)]
    for i, col in enumerate(colors):
        a = i * math.pi / 4
        x, y = C + math.cos(a) * 190, C + math.sin(a) * 190
        d.ellipse([x - 150, y - 150, x + 150, y + 150], fill=col + (170,))


def g_camera(d):
    d.rounded_rectangle([150, 300, 874, 770], radius=110, fill=WHITE)
    d.rounded_rectangle([370, 230, 654, 330], radius=40, fill=WHITE)
    d.ellipse([C - 175, C - 60, C + 175, C + 290], fill=(99, 99, 102, 255))
    d.ellipse([C - 95, C + 20, C + 95, C + 210], fill=WHITE)


def g_settings(d):
    for i in range(8):
        a = i * math.pi / 4
        x, y = C + math.cos(a) * 320, C + math.sin(a) * 320
        d.rounded_rectangle([x - 60, y - 60, x + 60, y + 60], radius=22, fill=WHITE)
    d.ellipse([C - 300, C - 300, C + 300, C + 300], fill=WHITE)
    d.ellipse([C - 130, C - 130, C + 130, C + 130], fill=(142, 142, 147, 255))


def g_music(d):
    d.ellipse([270, 620, 530, 810], fill=WHITE)
    d.rectangle([482, 250, 526, 720], fill=WHITE)
    d.polygon([(526, 250), (770, 330), (770, 460), (526, 380)], fill=WHITE)


def g_clock(d):
    d.ellipse([C - 380, C - 380, C + 380, C + 380], outline=WHITE, width=56)
    for i in range(12):
        a = i * math.pi / 6
        x0, y0 = C + math.cos(a) * 320, C + math.sin(a) * 320
        x1, y1 = C + math.cos(a) * 350, C + math.sin(a) * 350
        d.line([x0, y0, x1, y1], fill=WHITE, width=14)
    d.line([C, C, C, C - 240], fill=WHITE, width=46)
    d.line([C, C, C + 160, C + 90], fill=WHITE, width=46)
    d.line([C, C, C - 120, C + 190], fill=(255, 149, 0, 255), width=24)
    d.ellipse([C - 22, C - 22, C + 22, C + 22], fill=WHITE)


def g_calculator(d):
    d.rounded_rectangle([170, 170, 854, 330], radius=50, fill=WHITE)
    for r in range(3):
        for c in range(3):
            x = 170 + c * 245
            y = 390 + r * 165
            d.rounded_rectangle([x, y, x + 170, y + 110], radius=40, fill=WHITE)


def g_maps(d):
    d.polygon([(0, 230), (330, 130), (330, 900), (0, 800)], fill=(120, 200, 120, 255))
    d.polygon([(700, 160), (1024, 260), (1024, 860), (700, 760)], fill=(150, 215, 150, 255))
    d.line([(420, 1024), (470, 640), (620, 420), (600, 0)], fill=(120, 170, 230, 255), width=90, joint="curve")
    d.ellipse([600, 220, 780, 400], fill=(255, 59, 48, 255))
    d.ellipse([650, 270, 730, 350], fill=WHITE)


def g_weather(d):
    d.ellipse([560, 180, 820, 440], fill=(255, 214, 10, 255))
    d.ellipse([240, 380, 500, 640], fill=WHITE)
    d.ellipse([420, 320, 700, 600], fill=WHITE)
    d.ellipse([580, 400, 820, 640], fill=WHITE)
    d.rectangle([380, 500, 720, 630], fill=WHITE)


def g_notes(d):
    d.rectangle([0, 0, S, 250], fill=(255, 184, 0, 255))
    for i in range(3):
        y = 370 + i * 190
        d.rounded_rectangle([120, y, 904, y + 60], radius=30, fill=WHITE)


def g_reminders(d):
    cols = [(255, 59, 48), (255, 149, 0), (10, 132, 255)]
    for i, col in enumerate(cols):
        y = 260 + i * 250
        d.ellipse([150, y, 290, y + 140], fill=col + (255,))
        d.rounded_rectangle([350, y + 40, 880, y + 100], radius=30, fill=(200, 200, 205, 255))


def g_stocks(d):
    pts = [(100, 700), (280, 520), (440, 620), (640, 340), (820, 480), (920, 300)]
    d.line(pts, fill=WHITE, width=48, joint="curve")
    d.line([(100, 760), (920, 760)], fill=(120, 120, 128, 255), width=14)


def g_health(d):
    d.ellipse([300, 330, 560, 590], fill=(255, 45, 85, 255))
    d.ellipse([470, 330, 730, 590], fill=(255, 45, 85, 255))
    d.polygon([(310, 500), (720, 500), (515, 800)], fill=(255, 45, 85, 255))


def g_wallet(d):
    cards = [((120, 300), (10, 132, 255)), ((150, 420), (255, 149, 0)), ((180, 540), WHITE)]
    for (x, y), col in cards:
        d.rounded_rectangle([x, y, x + 724, y + 260], radius=60, fill=col)
    d.rounded_rectangle([180, 540, 904, 800], radius=60, fill=WHITE)
    d.rectangle([180, 620, 904, 690], fill=(230, 230, 235, 255))


def g_appstore(d):
    d.line([(360, 800), (C, 250)], fill=WHITE, width=80)
    d.line([(C, 250), (664, 800)], fill=WHITE, width=80)
    d.line([(430, 610), (594, 610)], fill=WHITE, width=80)


def g_contacts(d):
    d.ellipse([C - 140, 220, C + 140, 500], fill=WHITE)
    d.pieslice([C - 300, 520, C + 300, 1100], start=180, end=360, fill=WHITE)


def g_calendar(d):
    d.rounded_rectangle([170, 170, 854, 854], radius=90, fill=WHITE)
    d.rectangle([170, 170, 854, 340], fill=(255, 59, 48, 255))
    d.text((C, 420), "ПН", font=font(130), anchor="mm", fill=(255, 59, 48, 255))
    d.text((C, 660), "21", font=font(300), anchor="mm", fill=(20, 20, 20, 255))


def g_voicememos(d):
    heights = [80, 160, 260, 380, 260, 160, 80, 140, 240, 340, 240, 140]
    x = 130
    for h in heights:
        d.rounded_rectangle([x, C - h, x + 46, C + h], radius=23, fill=WHITE)
        x += 64


def g_compass(d):
    d.ellipse([C - 380, C - 380, C + 380, C + 380], outline=WHITE, width=40)
    d.polygon([(C, C - 300), (C + 90, C), (C, C + 300), (C - 90, C)], fill=WHITE)
    d.polygon([(C, C - 300), (C + 90, C), (C, C)], fill=(255, 59, 48, 255))
    d.ellipse([C - 24, C - 24, C + 24, C + 24], fill=WHITE)


def g_measure(d):
    d.rounded_rectangle([100, 430, 924, 590], radius=30, fill=(255, 214, 10, 255))
    for i in range(10):
        x = 140 + i * 76
        h = 60 if i % 2 else 100
        d.rectangle([x, 430, x + 14, 430 + h], fill=(20, 20, 20, 255))


APPS = {
    "com.apple.mobilesafari": ((255, 255, 255), g_safari),
    "com.apple.MobileSMS": ((52, 199, 89), g_messages),
    "com.apple.mobilephone": ((52, 199, 89), g_phone),
    "com.apple.mobilemail": ((30, 111, 242), g_mail),
    "com.apple.mobileslideshow": ((255, 255, 255), g_photos),
    "com.apple.camera": ((99, 99, 102), g_camera),
    "com.apple.Preferences": ((142, 142, 147), g_settings),
    "com.apple.Music": ((250, 45, 72), g_music),
    "com.apple.mobiletimer": ((0, 0, 0), g_clock),
    "com.apple.calculator": ((255, 149, 0), g_calculator),
    "com.apple.Maps": ((255, 255, 255), g_maps),
    "com.apple.weather": ((46, 155, 255), g_weather),
    "com.apple.mobilenotes": ((255, 214, 10), g_notes),
    "com.apple.reminders": ((255, 255, 255), g_reminders),
    "com.apple.stocks": ((0, 0, 0), g_stocks),
    "com.apple.Health": ((255, 255, 255), g_health),
    "com.apple.Passbook": ((0, 0, 0), g_wallet),
    "com.apple.AppStore": ((10, 132, 255), g_appstore),
    "com.apple.MobileAddressBook": ((142, 142, 147), g_contacts),
    "com.apple.mobilecal": ((255, 255, 255), g_calendar),
    "com.apple.VoiceMemos": ((0, 0, 0), g_voicememos),
    "com.apple.compass": ((0, 0, 0), g_compass),
    "com.apple.measure": ((0, 0, 0), g_measure),
}

for bundle, (bg, glyph) in APPS.items():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    squircle(d, bg + (255,) if len(bg) == 3 else bg)
    glyph(d)
    img.save(OUT / f"{bundle}.png")

print(f"drawn {len(APPS)} icons into {OUT}")
