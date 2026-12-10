<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** обчислює в реальному часі та як прогноз ефективність метеорних потоків для радіоаматорських зв'язків **meteor scatter** (50–432 МГц): де знаходяться радіанти, які гарячі точки (hot spots) використовувати, коли траса працює найкраще і скільки сигналу доходить.
Автор — Костянтино Черротта (Costantino Cerrotta) IC8TEM. Безкоштовно, для Windows, Linux, Raspberry Pi і Mac. Інтерфейс 37 мовами (словацьку додано 27/11/2026), wiki та посібники — 36 мовами.

![Розрахунок прогнозу: вигляд неба, карта траси та гарячі точки](docs/screenshots/readme/en-1.png)

## Що вона робить
- **Розрахунок прогнозу**: вигляд неба з радіантами, карта траси з Hot A / Hot B, пелюстка антени, зони PREV і найкращі азимути; підсумкова смуга з ефективністю у вибраний момент (дата та години від −12 до +36 год).
- **Розрахунок ефективності** погодинно для кожного потоку, у порівнянні з формулою DH9GCD, з готовими налаштуваннями *Обережні* (за замовчуванням) і *Як у DJ5HG*.
- **Геометрія та втрати на трасі**: втрати на трасі (McKinley, ITU-R P.843) і енергетичний бюджет лінії з обережними значеннями.
- **Дані в реальному часі**: потік метеорних радарів SKiYMET (Collm, Sodankylä) з оцінкою на 50/144/432 МГц, радар GRAVES, збір MS-спотів із DX-кластера, Reverse Beacon Network і PSKReporter (також MQTT), поточний трафік на карті.
- **Технічні документи**: джерела з порівняннями, посібник із розрахунків і пояснення ефективності з усіма рівняннями.

![Погодинний розрахунок ефективності](docs/screenshots/readme/en-2.png)

![Потік метеорного радара](docs/screenshots/readme/en-3.png)

## Встановлення
Зі сторінки **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-біт: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) або портативний zip;
- **Linux**: `ya-ms_..._amd64.deb` або `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` або `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; оновлення — встановленням нового пакета);
- **FreeBSD amd64** (експериментально, не перевірено): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (див. `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` або 64- і 32-бітний tar.gz;
- **Linux ARM** (напр. Slackware ARM64, плати armv7l): `...-linux-arm64.tar.gz` або `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` або `...-mac-intel.dmg` (або app.zip). Якщо macOS блокує перший запуск: Системні параметри > Конфіденційність і безпека > **Усе одно відкрити**. На macOS 11-13: пакети `...-mac-legacy-...` (.NET 8).
- **Mac із Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (встановлюється в Applications/YA-MS);

Дані зберігаються в папці `data` поруч із програмою. Повні інструкції — у **[wiki](https://github.com/ic8tem/YA-MS/wiki)** та в `LEGGIMI.txt`.

З версії 1.8.0 YA-MS сама перевіряє на GitHub наявність нової версії й оновлюється одним клацанням (кнопка **Оновлення** внизу), зберігаючи папку `data`; якщо файлів програми бракує, вона пропонує завантажити їх знову.

## Основне джерело
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: як зв'язатися з усією Європою на УКХ цілий рік без великих засобів). Інші джерела наведено в програмі та у wiki.

## Збирання
Інсталятори створюються GitHub Actions (`.github/workflows/build.yml`) щоразу, коли оновлюється гілка `release` (версія з файлу `VERSION`). Локально: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Документи всіма мовами перезбираються за допомогою `tools/build_documenti.sh`.

Дані радарів належать їхнім власникам (Лейпцизький університет / IAP Kühlungsborn, Геофізична обсерваторія Sodankylä).

## Ліцензія
YA-MS безкоштовна для будь-якого некомерційного використання (особистого, радіоаматорського, для навчання та досліджень, також школами, асоціаціями та державними установами) на умовах PolyForm Noncommercial License 1.0.0 (файл [LICENSE.md](LICENSE.md); англійський текст має переважну силу). Комерційне використання без дозволу автора не допускається. Поширюється без будь-яких гарантій. Версії до 1.8.27 включно залишаються під GNU GPL-3.0. Повідомлення та сторонні частини: [NOTICE.md](NOTICE.md).

## Підтримайте проєкт
YA-MS безкоштовна. Якщо вона вам корисна, можете пригостити мене кавою на **[Ko-fi](https://ko-fi.com/ic8tem)**.
