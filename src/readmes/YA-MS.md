# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** computes, live and as a forecast, the efficiency of meteor showers for amateur-radio **meteor scatter** contacts (50–432 MHz): where the radiants are, which hot spots to use, when the path works best and how much signal arrives.
By Costantino Cerrotta IC8TEM. Free, for Windows, Linux, Raspberry Pi and Mac. Interface in 37 languages (Slovak added on 27/11/2026), wiki and manuals in 36.

![Forecast calculation: sky view, path map and hot spots](docs/screenshots/readme/en-1.png)

## What it does
- **Forecast calculation**: sky view with the radiants, path map with Hot A / Hot B, antenna lobe, PREV zones and best headings; a summary strip with the efficiency at the chosen moment (date and hours from −12 to +36 h).
- **Efficiency calculation** hour by hour for every shower, compared with the DH9GCD formula, with the ready-made settings *Cautious* (default) and *As DJ5HG*.
- **Geometry and path loss**: path loss (McKinley, ITU-R P.843) and link budget with cautious values.
- **Live data**: flux of the SKiYMET meteor radars (Collm, Sodankylä) with an estimate at 50/144/432 MHz, the GRAVES radar, collection of MS spots from DX cluster, Reverse Beacon Network and PSKReporter (also MQTT), live traffic on a map.
- **Technical documents**: sources with comparisons, calculation manual and efficiency explanation with all the equations.

![Hourly efficiency calculation](docs/screenshots/readme/en-2.png)

![Meteor radar flux](docs/screenshots/readme/en-3.png)

## Installation
From the **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** page:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) or the portable zip;
- **Linux**: `ya-ms_..._amd64.deb` or `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` or `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; update by installing the new package);
- **FreeBSD amd64** (experimental, untested): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (see `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` or the 64- and 32-bit tar.gz;
- **Linux ARM** (e.g. Slackware ARM64, armv7l boards): `...-linux-arm64.tar.gz` or `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` or `...-mac-intel.dmg` (or the app.zip). If macOS blocks the first launch: System Settings > Privacy & Security > **Open Anyway**. On macOS 11-13: the `...-mac-legacy-...` packages (.NET 8).
- **Mac with Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installs to Applications/YA-MS);

Data stay in the `data` folder next to the program. Full instructions in the **[wiki](https://github.com/ic8tem/YA-MS/wiki)** and in `LEGGIMI.txt`.

From 1.8.0 YA-MS checks GitHub for a new version by itself and updates with one click (**Updates** button at the bottom), keeping the `data` folder; if program files are missing it offers to download them again.

## Main source
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026, 1/2027 (Meteor scatter: how to reach all of Europe on VHF all year round without great means). The other sources are listed in the program and in the wiki.

## Building
The installers are produced by GitHub Actions (`.github/workflows/build.yml`) whenever the `release` branch is updated (version from the `VERSION` file). Locally: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. The documents in all languages are rebuilt with `tools/build_documenti.sh`.

Radar data belong to their owners (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## License
YA-MS is free of charge for any noncommercial use (personal, amateur radio, study and research, also by schools, associations and public bodies) under the PolyForm Noncommercial License 1.0.0 (file [LICENSE.md](LICENSE.md); the English text is authoritative). Commercial use is not allowed without the author's permission. It is distributed without any warranty. Versions up to 1.8.27 remain under the GNU GPL-3.0. Notice and third-party parts: [NOTICE.md](NOTICE.md).

## Support the project
YA-MS is free. If you find it useful, you can buy me a coffee on **[Ko-fi](https://ko-fi.com/ic8tem)**.
