<!-- orig -->
# YA-MS

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** berechnet live und als Vorhersage die Effektivität der Meteorströme für **Meteorscatter**-Verbindungen im Amateurfunk (50–432 MHz): wo die Radianten stehen, welche Hot Spots zu nutzen sind, wann die Strecke am besten geht und wie viel Signal ankommt.
Von Costantino Cerrotta IC8TEM. Kostenlos, für Windows, Linux, Raspberry Pi und Mac. Oberfläche in 37 Sprachen (seit 27.11.2026 auch Slowakisch), Wiki und Handbücher in 36.

![Vorhersageberechnung: Himmelsansicht, Streckenplan und Hot Spots](docs/screenshots/readme/de-1.png)

## Was es kann
- **Vorhersageberechnung**: Himmelsansicht mit den Radianten, Streckenplan mit Hot A / Hot B, Antennenkeule, PREV-Zonen und besten Richtungen; eine Übersichtsleiste mit der Effektivität zum gewählten Zeitpunkt (Datum und Stunden von −12 bis +36 h).
- **Effektivitätsberechnung** Stunde für Stunde für jeden Strom, mit dem Vergleich zur Formel von DH9GCD und den fertigen Einstellungen *Vorsichtig* (Standard) und *Wie DJ5HG*.
- **Geometrie und Streckendämpfung**: Streckendämpfung (McKinley, ITU-R P.843) und Streckenbilanz mit vorsichtigen Werten.
- **Live-Daten**: Fluss der SKiYMET-Meteorradare (Collm, Sodankylä) mit einer Schätzung für 50/144/432 MHz, das GRAVES-Radar, Sammlung der MS-Spots aus DX-Cluster, Reverse Beacon Network und PSKReporter (auch MQTT), Live-Verkehr auf der Karte.
- **Technische Dokumente**: Quellen mit Vergleichen, Rechenhandbuch und Erklärung der Effektivität mit allen Gleichungen.

![Stündliche Effektivitätsberechnung](docs/screenshots/readme/de-2.png)

![Fluss der Meteorradare](docs/screenshots/readme/de-3.png)

## Installation
Von der Seite **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32 Bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) oder das portable Zip;
- **Linux**: `ya-ms_..._amd64.deb` oder `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` oder `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; Aktualisierung durch Installation des neuen Pakets);
- **FreeBSD amd64** (experimentell, ungetestet): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (siehe `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` oder die tar.gz für 64 und 32 Bit;
- **Linux ARM** (z. B. Slackware ARM64, armv7l-Boards): `...-linux-arm64.tar.gz` oder `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` oder `...-mac-intel.dmg` (oder das app.zip). Blockiert macOS den ersten Start: Systemeinstellungen > Datenschutz & Sicherheit > **Dennoch öffnen**. Unter macOS 11-13: die Pakete `...-mac-legacy-...` (.NET 8).
- **Mac mit Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installiert nach Programme/YA-MS);

Die Daten bleiben im Ordner `data` neben dem Programm. Vollständige Anleitung im **[Wiki](https://github.com/ic8tem/YA-MS/wiki/Home-de)** und in `LEGGIMI.txt`.

Ab 1.8.0 prüft YA-MS selbst auf GitHub, ob es eine neue Version gibt, und aktualisiert sich mit einem Klick (Schaltfläche **Aktualisierungen** unten), wobei der Ordner `data` erhalten bleibt; fehlen Programmdateien, bietet es an, sie erneut herunterzuladen.

## Hauptquelle
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026, 1/2027 (Meteorscatter: ganz Europa auf UKW das ganze Jahr ohne großen Aufwand). Die weiteren Quellen stehen im Programm und im Wiki.

## Kompilieren
Die Installationsprogramme erstellt GitHub Actions (`.github/workflows/build.yml`) bei jeder Aktualisierung des Zweigs `release` (Version aus der Datei `VERSION`). Lokal: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Die Dokumente in allen Sprachen werden mit `tools/build_documenti.sh` neu erzeugt.

Die Radardaten gehören ihren Betreibern (Universität Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Lizenz
YA-MS ist für jede nichtkommerzielle Nutzung kostenlos (privat, Amateurfunk, Studium und Forschung, auch durch Schulen, Vereine und öffentliche Einrichtungen) gemäß der PolyForm Noncommercial License 1.0.0 (Datei [LICENSE.md](LICENSE.md); maßgeblich ist der englische Text). Eine kommerzielle Nutzung ist ohne Erlaubnis des Autors nicht gestattet. Es wird ohne jede Gewährleistung verteilt. Versionen bis 1.8.27 bleiben unter der GNU GPL-3.0. Hinweis und Teile Dritter: [NOTICE.md](NOTICE.md).

## Projekt unterstützen
YA-MS ist kostenlos. Wenn es dir nützt, kannst du mir auf **[Ko-fi](https://ko-fi.com/ic8tem)** einen Kaffee spendieren.
