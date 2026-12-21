#!/usr/bin/env python3
"""Собирает пак иконок из assets/icons-src/ в n0Icons.theme и .deb.

Использование:
    python3 tools/build_iconpack.py <output_dir>

Каждая иконка: assets/icons-src/<bundleid>.png (любой размер, лучше 1024).
Результат: <output_dir>/n0Icons.theme/IconBundles/<bundleid>@2x.png (120)
          и <bundleid>@3x.png (180), Info.plist темы и
          com.n0.icons_<version>_iphoneos-arm64.deb, готовый для репозитория.
"""
import hashlib
import io
import plistlib
import sys
import tarfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "icons-src"
VERSION = "0.1.1"
PKG = "com.n0.icons"
SCALES = {"2x": 120, "3x": 180}

CONTROL = f"""Package: {PKG}
Name: n0Icons
Version: {VERSION}
Architecture: iphoneos-arm64
Description: Пак иконок n0Icons для iOS 15 (iPhone 6s). Применять через SnowBoard или Iconator.
Maintainer: noplezx <295468571+n0pl3zx@users.noreply.github.com>
Author: noplezx
Section: Themes
Depends: firmware (>= 15.0)
Icon: https://n0pl3zx.github.io/noplezx-tweaks/icons/n0Icons.png
"""


def ar_entry(name: str, data: bytes) -> bytes:
    header = f"{name:<16}{0:<12}{0:<6}{0:<6}100644  {len(data):<10}`\n".encode()
    pad = b"\n" if len(data) % 2 else b""
    return header + data + pad


def tar_gz(files: dict) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        dirs = set()
        for name in files:
            parts = name.split("/")
            for i in range(1, len(parts)):
                dirs.add("/".join(parts[:i]) + "/")
        for name in sorted(dirs):
            ti = tarfile.TarInfo(name)
            ti.type = tarfile.DIRTYPE
            ti.mode = 0o755
            ti.mtime = 0
            tf.addfile(ti)
        for name, data in files.items():
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            ti.mode = 0o644
            ti.mtime = 0
            tf.addfile(ti, io.BytesIO(data))
    return buf.getvalue()


def main(argv):
    out_dir = Path(argv[1]) if len(argv) > 1 else ROOT / "build"
    out_dir = out_dir.resolve()
    theme = out_dir / "n0Icons.theme"
    bundles = theme / "IconBundles"
    bundles.mkdir(parents=True, exist_ok=True)

    pngs = sorted(SRC.glob("*.png"))
    if not pngs:
        print(f"нет иконок в {SRC}")
        return 1

    for png in pngs:
        bundle = png.stem
        im = Image.open(png).convert("RGBA")
        for scale, size in SCALES.items():
            im.resize((size, size), Image.LANCZOS).save(bundles / f"{bundle}@{scale}.png")

    info = {"PackageName": "n0Icons", "ThemeName": "n0Icons"}
    (theme / "Info.plist").write_bytes(plistlib.dumps(info))

    # раскладка rootless темы + control, всё одной папкой
    layout_files = {}
    for f in (theme / "IconBundles").glob("*.png"):
        layout_files[f"./var/jb/Library/Themes/n0Icons.theme/IconBundles/{f.name}"] = f.read_bytes()
    layout_files["./var/jb/Library/Themes/n0Icons.theme/Info.plist"] = (theme / "Info.plist").read_bytes()

    data_tar = tar_gz(layout_files)
    control_tar = tar_gz({"./control": CONTROL.encode()})

    deb = b"!<arch>\n"
    deb += ar_entry("debian-binary", b"2.0\n")
    deb += ar_entry("control.tar.gz", control_tar)
    deb += ar_entry("data.tar.gz", data_tar)

    deb_path = out_dir / f"{PKG}_{VERSION}_iphoneos-arm64.deb"
    deb_path.write_bytes(deb)
    print(f"icons: {len(pngs)} x {len(SCALES)} scales")
    print(f"theme: {theme}")
    print(f"deb:   {deb_path} ({len(deb)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
