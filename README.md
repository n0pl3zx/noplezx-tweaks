# noplezx tweaks — репозиторий твиков для Sileo / Zebra (rootless)

Репозиторий APT для менеджеров пакетов **Sileo, Zebra, Cydia** под
**rootless-джейлбрейк**, в первую очередь — **iPhone 6s на iOS 15 (palera1n rootless)**.

> ⚠️ **Rootless ≠ rootful — это самое важное:**
>
> | | Rootful (checkra1n, unc0ver) | Rootless (palera1n rootless, Dopamine) |
> |---|---|---|
> | Куда ставятся твики | `/usr/lib`, `/Library/...` | `/var/jb/usr/lib`, `/var/jb/Library/...` |
> | Архитектура в пакете `.deb` | `iphoneos-arm` | `iphoneos-arm64` |
> | Совместимость | Твики «сверху» не встанут без пересборки | Этот репозиторий собирает **только rootless** |
>
> Перед установкой чужого твика с больших репозиториев (Havoc, Packix...) проверяй,
> что он именно **rootless**. Если менеджер пишет «architecture mismatch» — это оно.

## Что уже есть в проекте

```
noplezx-tweaks/
├── README.md                  ← этот файл
├── TWEAK_IDEAS.md             ← 12 идей твиков под iPhone 6s (A9) + сложность/риск
├── repo/                      ← ЭТО публикуется на GitHub Pages = адрес репозитория
│   ├── index.html             ← лендинг с кнопками «Добавить в Sileo/Zebra»
│   ├── debs/                  ← сюда кладутся собранные .deb
│   ├── Packages               ← генерируется скриптом, руками не править
│   ├── Packages.gz            ← генерируется скриптом
│   └── Release                ← генерируется скриптом
├── tools/
│   └── generate_repo.py       ← генератор Packages/Release из папки debs/
└── tweaks/                    ← исходники твиков (Theos, Logos)
    ├── NoplezxNoDock/             ← убирает фон дока
    ├── NoplezxVolumeStep/         ← более плавная регулировка громкости
    └── NoplezxClockSeconds/       ← секунды в статус-баре (экспериментально)
```

## Как опубликовать репозиторий (GitHub Pages)

### Вариант А — простой (рекомендуется на старт)
1. Создай новый репозиторий на GitHub, например `noplezx-tweaks` (имя станет частью адреса).
2. Загрузи в него **содержимое папки `repo/`** (не саму папку, а то что внутри:
   `index.html`, `Packages`, `Release`, `Packages.gz`, `debs/...`).
3. В репозитории: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main, / (root)** → Save.
4. Через минуту адрес репозитория: `https://ТВОЙ_ЮЗЕРНЕЙМ.github.io/ИМЯ_РЕПО/`

### Вариант Б — один репозиторий на всё (исходники + сайт)
Положи этот проект целиком в GitHub и включи GitHub Pages через workflow
`.github/workflows/deploy-repo.yml` (шаблон — в конце этого README), который
публикует только подпапку `repo/`.

## Как добавить адрес в Sileo / Zebra

Замени плейсхолдер `https://USERNAME.github.io/REPO/` на свой адрес:

- **Sileo:** вкладка Sources → `+` → вставь URL → Add. Либо открой с телефона ссылку
  `sileo://source/https://USERNAME.github.io/REPO/`
- **Zebra:** вкладка Sources → `+` → вставь URL. Либо `zebra://sources/add/https://USERNAME.github.io/REPO/`
- **Cydia:** Sources → Edit → Add → `https://USERNAME.github.io/REPO/`

## Как собрать свой твик

Нужен **Mac или Linux** (на Windows — WSL2 + Ubuntu). Theos на чистом Windows не работает.

```bash
# 1) Поставить Theos (один раз)
bash -c "$(curl -fsSL https://raw.githubusercontent.com/theos/theos/master/bin/install-theos)"

# 2) Склонировать проект и собрать твик, например NoplezxNoDock
cd tweaks/NoplezxNoDock
make clean package      # в корне Theos-проекта, нужен SDK iOS 15+
# .deb появится в tweaks/NoplezxNoDock/packages/com.noplezx.nodock_1.0_iphoneos-arm64.deb
```

В `Makefile` каждого твика уже стоит главное для rootless:

```makefile
TARGET := iphone:clang:latest:15.0
THEOS_PACKAGE_SCHEME = rootless   # ← без этой строчки пакет соберётся rootful и не встанет
```

После сборки `.deb`:
```bash
cp packages/*.deb ../../repo/debs/
python3 ../../tools/generate_repo.py ../../repo
# затем закоммитить и запушить обновлённую папку repo/ на GitHub
```

## Как выпустить обновление репозитория

1. Положи новые `.deb` в `repo/debs/`
2. `python3 tools/generate_repo.py repo`
3. `git add . && git commit -m "new tweak" && git push`
4. Подожди ~1 минуту, пока GitHub Pages обновится. В Sileo/Zebra нажми Refresh.

## Если твик не устанавливается — чеклист

1. `Architecture mismatch` → пакет rootful (`iphoneos-arm`), нужен rootless (`iphoneos-arm64`) либо пересборка с `THEOS_PACKAGE_SCHEME = rootless`.
2. Sileo пишет «cannot install» / ошибка dpkg → открой пакет, посмотри `Depends:` в `control`
   (часто не хватает `firmware (>= 15.0)` или пакета нет под твою iOS).
3. Твик встал, но не работает → проверь `Filter` в `*.plist` (нужен лишний/не тот bundle),
   и что SpringBoard перезапустился (`killall SpringBoard` / кнопка Respring в менеджере).
4. После перезагрузки телефон вылетел в джейл не тем режимом → palera1n semi-tethered:
   телефон надо снова запускать с компьютера (`palera1n -f` для rootless), это нормально.

---
### Шаблон workflow для варианта Б (`.github/workflows/deploy-repo.yml`)

```yaml
name: Deploy repo to Pages
on: { push: { branches: [main] } }
permissions: { contents: read, pages: write, id-token: write }
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: { name: github-pages }
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with: { path: repo }
      - uses: actions/deploy-pages@v4
```
