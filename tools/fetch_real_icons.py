"""Скачивает реальные iOS-27-стиль иконки с GitHub и раскладывает их
в assets/icons-src/<bundleid>.png для tools/build_iconpack.py.

Источники (публичные паки iOS 26/27 иконок):
  mundusnovus/ios27icons        - стиль night, папки apple/apps/vigiltech
  harshpreeetsingh/iOS-27-Icon-Pack - Android-пак, drawable-nodpi

Сопоставление имя-файла -> bundle id идёт по словарю KNOWN. Иконки,
для которых bundle id неизвестен, пропускаются (лучше меньше, но точных).
"""
import io
import json
import urllib.request
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "assets" / "icons-src"
OUT.mkdir(parents=True, exist_ok=True)

SOURCES = [
    ("mundusnovus/ios27icons", "main", "icons/night/apple"),
    ("mundusnovus/ios27icons", "main", "icons/night/apps"),
    ("mundusnovus/ios27icons", "main", "icons/night/vigiltech"),
    ("harshpreeetsingh/iOS-27-Icon-Pack", "main", "app/src/main/res/drawable-nodpi"),
]

KNOWN = {
    # Apple
    "appstore": "com.apple.AppStore", "applestore": "com.apple.AppStore",
    "books": "com.apple.iBooks", "calculator": "com.apple.calculator",
    "calendar": "com.apple.mobilecal", "camera": "com.apple.camera",
    "clock": "com.apple.mobiletimer", "compass": "com.apple.compass",
    "contacts": "com.apple.MobileAddressBook", "facetime": "com.apple.facetime",
    "files": "com.apple.DocumentsApp", "findmy": "com.apple.findmy",
    "health": "com.apple.Health", "home": "com.apple.Home",
    "itunes": "com.apple.MobileStore", "itunesstore": "com.apple.MobileStore",
    "mail": "com.apple.mobilemail", "maps": "com.apple.Maps",
    "measure": "com.apple.measure", "messages": "com.apple.MobileSMS",
    "music": "com.apple.Music", "news": "com.apple.news",
    "notes": "com.apple.mobilenotes", "phone": "com.apple.mobilephone",
    "photos": "com.apple.mobileslideshow", "podcasts": "com.apple.podcasts",
    "reminders": "com.apple.reminders", "safari": "com.apple.mobilesafari",
    "settings": "com.apple.Preferences", "shortcuts": "com.apple.shortcuts",
    "stocks": "com.apple.stocks", "tips": "com.apple.tips",
    "tv": "com.apple.tv", "videos": "com.apple.videos",
    "voicememos": "com.apple.VoiceMemos", "wallet": "com.apple.Passbook",
    "watch": "com.apple.Bridge", "weather": "com.apple.weather",
    "translate": "com.apple.Translate", "magnifier": "com.apple.Magnifier",
    # третьи стороны
    "airbnb": "com.airbnb.Airbnb", "amazon": "com.amazon.Amazon",
    "spotify": "com.spotify.client", "telegram": "ph.telegra.Te",
    "whatsapp": "net.whatsapp.WhatsApp", "youtube": "com.google.ios.youtube",
    "instagram": "com.burbn.instagram", "facebook": "com.facebook.Facebook",
    "snapchat": "com.toyopagroup.picaboo", "discord": "com.hammerandchisel.discord",
    "twitter": "com.atebits.Tweetie2", "x": "com.atebits.Tweetie2",
    "tiktok": "com.zhiliaoapp.musically", "netflix": "com.netflix.Netflix",
    "uber": "com.ubercab.UberClient", "gmail": "com.google.GmailApp",
    "googlemaps": "com.google.Maps", "chrome": "com.google.chrome.ios",
    "google": "com.google.GoogleMobile", "drive": "com.google.Drive",
    "shazam": "com.shazam.Shazam", "soundcloud": "com.soundcloud.TouchApp",
    "reddit": "com.reddit.Reddit", "twitch": "tv.twitch",
    "vimeo": "com.vimeo.vimeo", "linkedin": "com.linkedin.LinkedIn",
    "pinterest": "pinterest", "paypal": "com.yourcompany.PPClient",
    "ebay": "com.ebay.iphone", "aliexpress": "com.alibaba.iAliexpress",
    "booking": "com.booking.Booking", "vk": "com.vk.vkclient",
    "viber": "com.viber", "skype": "com.skype.skype",
    "zoom": "us.zoom.videomeetings", "teams": "com.microsoft.skype.teams",
    "word": "com.microsoft.Office.Word", "excel": "com.microsoft.Office.Excel",
    "powerpoint": "com.microsoft.Office.Powerpoint",
    "outlook": "com.microsoft.Office.Outlook", "onenote": "com.microsoft.onenote",
    "minecraft": "com.mojang.minecraftpe", "subwaysurfers": "com.kiloo.subwaysurf",
    "genshinimpact": "com.miHoYo.GenshinImpact", "pubg": "com.tencent.ig",
    "clashroyale": "com.supercell.magic", "brawlstars": "com.supercell.laser",
    "clashofclans": "com.supercell.scotch", "duolingo": "com.duolingo.DuolingoMobile",
    "notion": "notion.id", "dropbox": "com.getdropbox.Dropbox",
    "slack": "com.tinyspeck.chatlyio", "trello": "com.fogcreek.trello",
    "edge": "com.microsoft.edge.ios", "disneyplus": "com.disney.disneyplus",
    "hulu": "com.hulu.plus", "primevideo": "com.amazon.aiv.AIVApp",
    "hbomax": "com.wbd.stream", "paramountplus": "com.cbs.app",
    "soundhound": "com.melodis.midomiMusicIdentifier",
    "uber eats": "com.ubercab.UberEats", "ubereats": "com.ubercab.UberEats",
    "doordash": "com.dd.doordash", "instacart": "com.instacart.Instacart",
    "tinder": "com.cardify.tinder", "bumble": "com.bumble.app",
    "clubhouse": "com.clubhouse.app", "telegramx": "org.telegram.TelegramHD",
    "signal": "org.whispersystems.signal",
}


def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "noplezx-icon-fetch"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "noplezx-icon-fetch"})
    return urllib.request.urlopen(req, timeout=120).read()


found, saved = 0, 0
for repo, branch, path in SOURCES:
    listing = api(f"https://api.github.com/repos/{repo}/contents/{path}?ref={branch}")
    for entry in listing:
        if entry.get("type") != "file":
            continue
        name = entry["name"]
        stem = Path(name).stem.lower().replace("_", " ").replace("-", " ").strip()
        bundle = KNOWN.get(stem) or KNOWN.get(stem.replace(" ", ""))
        if not bundle:
            continue
        found += 1
        target = OUT / f"{bundle}.png"
        raw = entry.get("download_url")
        if not raw:
            continue
        try:
            im = Image.open(io.BytesIO(fetch(raw))).convert("RGBA")
        except Exception as exc:
            print("skip", name, exc)
            continue
        if min(im.size) < 1024:
            im = im.resize((1024, 1024), Image.LANCZOS)
        im.save(target)
        saved += 1

print(f"matched: {found}, saved: {saved}, total icons-src: {len(list(OUT.glob('*.png')))}")
