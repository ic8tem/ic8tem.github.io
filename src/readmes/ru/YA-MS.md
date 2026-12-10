<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** рассчитывает в реальном времени и в виде прогноза эффективность метеорных потоков для радиолюбительских связей **meteor scatter** (50–432 МГц): где находятся радианты, какие «горячие точки» использовать, когда трасса работает лучше всего и какой сигнал приходит.
Автор — Costantino Cerrotta IC8TEM. Бесплатно, для Windows, Linux, Raspberry Pi и Mac. Интерфейс на 37 языках (словацкий добавлен 27/11/2026), wiki и руководства — на 36.

![Прогнозный расчёт: вид неба, карта трассы и горячие точки](docs/screenshots/readme/en-1.png)

## Что делает программа
- **Прогнозный расчёт**: вид неба с радиантами, карта трассы с Hot A / Hot B, лепесток антенны, зоны PREV и лучшие азимуты; сводная полоса с эффективностью в выбранный момент (дата и часы от −12 до +36 ч).
- **Расчёт эффективности** по часам для каждого потока, в сравнении с формулой DH9GCD, с готовыми наборами настроек *Осторожный* (по умолчанию) и *Как у DJ5HG*.
- **Геометрия и потери на трассе**: потери на трассе (McKinley, ITU-R P.843) и энергетический бюджет линии с осторожными значениями.
- **Данные в реальном времени**: поток метеоров по радарам SKiYMET (Collm, Sodankylä) с оценкой на 50/144/432 МГц, радар GRAVES, сбор MS-спотов из DX-кластера, Reverse Beacon Network и PSKReporter (также MQTT), трафик в реальном времени на карте.
- **Технические документы**: источники со сравнениями, руководство по расчётам и объяснение эффективности со всеми формулами.

![Почасовой расчёт эффективности](docs/screenshots/readme/en-2.png)

![Поток по данным метеорного радара](docs/screenshots/readme/en-3.png)

## Установка
Со страницы **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-бит: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) или портативный zip;
- **Linux**: `ya-ms_..._amd64.deb` или `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` или `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; обновление — установкой нового пакета);
- **FreeBSD amd64** (экспериментально, не тестировалось): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (см. `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` или tar.gz для 64 и 32 бит;
- **Linux ARM** (например, Slackware ARM64, платы armv7l): `...-linux-arm64.tar.gz` или `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` или `...-mac-intel.dmg` (или app.zip). Если macOS блокирует первый запуск: Системные настройки > Конфиденциальность и безопасность > **Всё равно открыть**. На macOS 11-13: пакеты `...-mac-legacy-...` (.NET 8).
- **Mac с Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (устанавливается в Applications/YA-MS);

Данные хранятся в папке `data` рядом с программой. Полные инструкции — в **[wiki](https://github.com/ic8tem/YA-MS/wiki)** и в `LEGGIMI.txt`.

Начиная с 1.8.0 YA-MS сам проверяет на GitHub наличие новой версии и обновляется одним щелчком (кнопка **Обновления** внизу), сохраняя папку `data`; если файлы программы отсутствуют, он предлагает скачать их заново.

## Основной источник
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: как связаться со всей Европой на УКВ круглый год без больших средств). Остальные источники перечислены в программе и в wiki.

## Сборка
Установщики создаются GitHub Actions (`.github/workflows/build.yml`) при каждом обновлении ветки `release` (версия берётся из файла `VERSION`). Локально: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Документы на всех языках пересобираются с помощью `tools/build_documenti.sh`.

Данные радаров принадлежат их владельцам (Лейпцигский университет / IAP Kühlungsborn, Геофизическая обсерватория Sodankylä).

## Лицензия
YA-MS бесплатен для любого некоммерческого использования (личного, радиолюбительского, учебного и исследовательского, в том числе школами, ассоциациями и государственными организациями) на условиях PolyForm Noncommercial License 1.0.0 (файл [LICENSE.md](LICENSE.md); имеет силу английский текст). Коммерческое использование без разрешения автора не допускается. Распространяется без каких-либо гарантий. Версии до 1.8.27 включительно остаются под GNU GPL-3.0. Уведомление и сторонние компоненты: [NOTICE.md](NOTICE.md).

## Поддержать проект
YA-MS бесплатен. Если он вам полезен, вы можете угостить меня кофе на **[Ko-fi](https://ko-fi.com/ic8tem)**.
