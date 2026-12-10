<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** bereken, regstreeks en as voorspelling, die doeltreffendheid van meteoorreëns vir radioamateur-**meteor scatter**-kontakte (50–432 MHz): waar die radiante is, watter hot spots om te gebruik, wanneer die pad die beste werk en hoeveel sein aankom.
Deur Costantino Cerrotta IC8TEM. Gratis, vir Windows, Linux, Raspberry Pi en Mac. Koppelvlak in 37 tale (Slowaaks bygevoeg op 27/11/2026), wiki en handleidings in 36.

![Voorspellingsberekening: hemelaansig, padkaart en hot spots](docs/screenshots/readme/en-1.png)

## Wat dit doen
- **Voorspellingsberekening**: hemelaansig met die radiante, padkaart met Hot A / Hot B, antennelob, PREV-sones en beste rigtings; 'n opsommingstrook met die doeltreffendheid op die gekose oomblik (datum en ure van −12 tot +36 h).
- **Doeltreffendheidsberekening** uur vir uur vir elke meteoorreën, vergelyk met die DH9GCD-formule, met die gereed-gemaakte instellings *Versigtig* (verstek) en *Soos DJ5HG*.
- **Geometrie en padverlies**: padverlies (McKinley, ITU-R P.843) en skakelbegroting met versigtige waardes.
- **Regstreekse data**: vloed van die SKiYMET-meteoorradars (Collm, Sodankylä) met 'n skatting by 50/144/432 MHz, die GRAVES-radar, insameling van MS-spots van DX cluster, Reverse Beacon Network en PSKReporter (ook MQTT), regstreekse verkeer op 'n kaart.
- **Tegniese dokumente**: bronne met vergelykings, berekeningshandleiding en verduideliking van die doeltreffendheid met al die vergelykings.

![Uurlikse doeltreffendheidsberekening](docs/screenshots/readme/en-2.png)

![Vloed van die meteoorradars](docs/screenshots/readme/en-3.png)

## Installasie
Vanaf die **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**-bladsy:
- **Windows**: `...-windows-x64-setup.exe` (32-bis: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) of die draagbare zip;
- **Linux**: `ya-ms_..._amd64.deb` of `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` of `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; dateer op deur die nuwe pakket te installeer);
- **FreeBSD amd64** (eksperimenteel, ongetoets): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (sien `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` of die 64- en 32-bis tar.gz;
- **Linux ARM** (bv. Slackware ARM64, armv7l-borde): `...-linux-arm64.tar.gz` of `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` of `...-mac-intel.dmg` (of die app.zip). As macOS die eerste begin blokkeer: Stelselinstellings > Privaatheid en sekuriteit > **Maak in elk geval oop**. Op macOS 11-13: die `...-mac-legacy-...`-pakkette (.NET 8).
- **Mac met Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installeer in Applications/YA-MS);

Data bly in die `data`-gids langs die program. Volledige instruksies in die **[wiki](https://github.com/ic8tem/YA-MS/wiki)** en in `LEGGIMI.txt`.

Vanaf 1.8.0 kyk YA-MS self op GitHub vir 'n nuwe weergawe en dateer met een klik op (**Opdaterings**-knoppie onderaan), terwyl die `data`-gids behou word; as programlêers ontbreek, bied dit aan om hulle weer af te laai.

## Hoofbron
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: hoe om die hele Europa op VHF die hele jaar deur sonder groot middele te bereik). Die ander bronne word in die program en in die wiki gelys.

## Bou
Die installeerders word deur GitHub Actions (`.github/workflows/build.yml`) gemaak wanneer die `release`-tak opgedateer word (weergawe uit die `VERSION`-lêer). Plaaslik: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Die dokumente in alle tale word herbou met `tools/build_documenti.sh`.

Radardata behoort aan hul eienaars (Universiteit van Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Lisensie
YA-MS is gratis vir enige niekommersiële gebruik (persoonlik, radioamateur, studie en navorsing, ook deur skole, verenigings en openbare liggame) onder die PolyForm Noncommercial License 1.0.0 (lêer [LICENSE.md](LICENSE.md); die Engelse teks is gesaghebbend). Kommersiële gebruik word nie sonder die outeur se toestemming toegelaat nie. Dit word sonder enige waarborg versprei. Weergawes tot 1.8.27 bly onder die GNU GPL-3.0. Kennisgewing en dele van derde partye: [NOTICE.md](NOTICE.md).

## Ondersteun die projek
YA-MS is gratis. As jy dit nuttig vind, kan jy vir my 'n koffie koop op **[Ko-fi](https://ko-fi.com/ic8tem)**.
