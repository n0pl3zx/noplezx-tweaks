#!/usr/bin/env python3
"""
Генератор APT-репозитория (Packages, Packages.gz, Release) из папки debs/.

Использование:
    python3 tools/generate_repo.py repo

Кладёт .deb файлы в <repo>/debs/, запускает скрипт — и в корне <repo>
обновляются Packages, Packages.gz и Release с хешами MD5/SHA1/SHA256.
Без внешних зависимостей (только стандартная библиотека Python 3.9+).
"""
import gzip
import hashlib
import io
import sys
import tarfile
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path

# --- Настройки репозитория (поменяй под себя) ---
ORIGIN = "noplezx tweaks"
LABEL = "noplezx tweaks"
SUITE = "stable"
VERSION = "1.0"
CODENAME = "stable"
ARCHITECTURES = "iphoneos-arm64"
COMPONENTS = "main"
DESCRIPTION = "Rootless tweaks for iPhone 6s (palera1n, iOS 15). Sileo/Zebra/Cydia source."
# ------------------------------------------------


def parse_ar(data: bytes):
    """Разобрать .deb (ar-архив) -> {имя_файла: байты}."""
    if not data.startswith(b"!<arch>\n"):
        raise ValueError("не ar-архив")
    entries = {}
    offset = 8
    long_names = b""
    while offset + 60 <= len(data):
        header = data[offset:offset + 60]
        name = header[0:16].decode("utf-8", "ignore").strip()
        size = int(header[48:58].decode("utf-8", "ignore").strip() or "0")
        body = data[offset + 60:offset + 60 + size]
        if name == "//":
            long_names = body
        elif name == "/":
            pass  # таблица символов, пропускаем
        elif name.startswith("#1/"):
            # имя хранится в начале тела (BSD-стиль)
            n = int(name[3:])
            entries[body[:n].decode("utf-8", "ignore")] = body[n:]
        elif name.startswith("/"):
            idx = int(name[1:])
            entries[long_names[idx:long_names.find(b"\n", idx)].decode("utf-8", "ignore").rstrip("/")] = body
        else:
            entries[name.rstrip("/")] = body
        offset += 60 + size + (size % 2)
    return entries


def read_control(deb_path: Path) -> str:
    entries = parse_ar(deb_path.read_bytes())
    control_name = next(
        (n for n in entries if n.startswith("control.tar")), None)
    if control_name is None:
        raise ValueError(f"{deb_path.name}: нет control.tar.* внутри .deb")
    raw = entries[control_name]
    # tarfile сам открывает gz/xz/bz2 через режим r:*
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:*") as tf:
        for member in tf.getmembers():
            if member.name.rstrip("/").endswith("control") and member.isfile():
                return tf.extractfile(member).read().decode("utf-8", "ignore").strip()
    raise ValueError(f"{deb_path.name}: файл control не найден внутри control.tar")


def build_packages(repo_dir: Path) -> str:
    debs_dir = repo_dir / "debs"
    deb_files = sorted(debs_dir.glob("*.deb")) if debs_dir.is_dir() else []
    blocks = []
    for deb in deb_files:
        control = read_control(deb)
        data = deb.read_bytes()
        md5 = hashlib.md5(data).hexdigest()
        sha1 = hashlib.sha1(data).hexdigest()
        sha256 = hashlib.sha256(data).hexdigest()
        block = (
            f"{control}\n"
            f"Filename: debs/{deb.name}\n"
            f"Size: {len(data)}\n"
            f"MD5sum: {md5}\n"
            f"SHA1: {sha1}\n"
            f"SHA256: {sha256}\n"
        )
        blocks.append(block)
    return "\n".join(blocks) + ("\n" if blocks else "")


def write_release(repo_dir: Path, packages_bytes: bytes, packages_gz_bytes: bytes):
    now = datetime.now(timezone.utc)
    lines = [
        f"Origin: {ORIGIN}",
        f"Label: {LABEL}",
        f"Suite: {SUITE}",
        f"Version: {VERSION}",
        f"Codename: {CODENAME}",
        f"Date: {format_datetime(now, usegmt=True)}",
        f"Architectures: {ARCHITECTURES}",
        f"Components: {COMPONENTS}",
        f"Description: {DESCRIPTION}",
        "",
    ]

    def section(title, algo):
        lines.append(f"{title}:")
        for name, blob in (("Packages", packages_bytes), ("Packages.gz", packages_gz_bytes)):
            h = hashlib.new(algo, blob).hexdigest()
            lines.append(f" {h} {len(blob):>16} {name}")
        lines.append("")

    section("MD5Sum", "md5")
    section("SHA1", "sha1")
    section("SHA256", "sha256")
    return ("\n".join(lines)).encode("utf-8")


def main(argv):
    repo_dir = Path(argv[1] if len(argv) > 1 else "repo").resolve()
    if not repo_dir.is_dir():
        print(f"Папка репозитория не найдена: {repo_dir}", file=sys.stderr)
        return 1
    (repo_dir / "debs").mkdir(exist_ok=True)

    packages = build_packages(repo_dir).encode("utf-8")
    (repo_dir / "Packages").write_bytes(packages)

    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", compresslevel=9, mtime=0) as gz:
        gz.write(packages)
    packages_gz = buf.getvalue()
    (repo_dir / "Packages.gz").write_bytes(packages_gz)

    (repo_dir / "Release").write_bytes(write_release(repo_dir, packages, packages_gz))

    count = len(list((repo_dir / "debs").glob("*.deb")))
    print(f"Готово: пакетов в репозитории: {count}")
    print(f"Обновлены: {repo_dir / 'Packages'}, Packages.gz, Release")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
