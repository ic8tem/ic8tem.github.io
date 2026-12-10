<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** vypočítava naživo aj ako predpoveď účinnosť meteorických rojov pre rádioamatérske spojenia **meteor scatter** (50–432 MHz): kde sú radianty, ktoré hot spoty použiť, kedy trasa funguje najlepšie a aký silný signál príde.
Autor: Costantino Cerrotta IC8TEM. Zadarmo, pre Windows, Linux, Raspberry Pi a Mac. Rozhranie v 37 jazykoch (slovenčina pridaná 27/11/2026), wiki a príručky v 36.

![Výpočet predpovede: pohľad na oblohu, mapa trasy a hot spoty](docs/screenshots/readme/en-1.png)

## Čo robí
- **Výpočet predpovede**: pohľad na oblohu s radiantmi, mapa trasy s Hot A / Hot B, lalok antény, zóny PREV a najlepšie smery; súhrnný pás s účinnosťou vo zvolenom okamihu (dátum a hodiny od −12 do +36 h).
- **Výpočet účinnosti** hodinu po hodine pre každý roj, porovnaný so vzorcom DH9GCD, s pripravenými nastaveniami *Opatrné* (predvolené) a *Ako DJ5HG*.
- **Geometria a útlm trasy**: útlm trasy (McKinley, ITU-R P.843) a energetická bilancia spoja s opatrnými hodnotami.
- **Živé údaje**: tok meteorických radarov SKiYMET (Collm, Sodankylä) s odhadom na 50/144/432 MHz, radar GRAVES, zber MS spotov z DX clustera, Reverse Beacon Network a PSKReporter (aj MQTT), živá prevádzka na mape.
- **Technické dokumenty**: zdroje s porovnaniami, výpočtová príručka a vysvetlenie účinnosti so všetkými rovnicami.

![Hodinový výpočet účinnosti](docs/screenshots/readme/en-2.png)

![Tok meteorického radaru](docs/screenshots/readme/en-3.png)

## Inštalácia
Zo stránky **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) alebo prenosný zip;
- **Linux**: `ya-ms_..._amd64.deb` alebo `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` alebo `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; aktualizácia inštaláciou nového balíka);
- **FreeBSD amd64** (experimentálne, neotestované): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (pozri `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` alebo 64- a 32-bitový tar.gz;
- **Linux ARM** (napr. Slackware ARM64, dosky armv7l): `...-linux-arm64.tar.gz` alebo `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` alebo `...-mac-intel.dmg` (alebo app.zip). Ak macOS zablokuje prvé spustenie: Systémové nastavenia > Súkromie a bezpečnosť > **Napriek tomu otvoriť**. Na macOS 11-13: balíky `...-mac-legacy-...` (.NET 8).
- **Mac s Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (inštaluje do Applications/YA-MS);

Údaje zostávajú v priečinku `data` vedľa programu. Úplné pokyny sú vo **[wiki](https://github.com/ic8tem/YA-MS/wiki)** a v `LEGGIMI.txt`.

Od verzie 1.8.0 YA-MS sám kontroluje na GitHube novú verziu a aktualizuje sa jedným kliknutím (tlačidlo **Aktualizácie** dole), pričom zachová priečinok `data`; ak chýbajú súbory programu, ponúkne ich opätovné stiahnutie.

## Hlavný zdroj
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: ako sa celý rok spojiť s celou Európou na VKV bez veľkých prostriedkov). Ostatné zdroje sú uvedené v programe a vo wiki.

## Zostavenie
Inštalátory vytvára GitHub Actions (`.github/workflows/build.yml`) pri každej aktualizácii vetvy `release` (verzia zo súboru `VERSION`). Lokálne: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumenty vo všetkých jazykoch sa znovu zostavujú pomocou `tools/build_documenti.sh`.

Údaje radarov patria ich vlastníkom (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licencia
YA-MS je bezplatný na akékoľvek nekomerčné použitie (osobné, rádioamatérske, štúdium a výskum, aj školami, združeniami a verejnými inštitúciami) podľa licencie PolyForm Noncommercial License 1.0.0 (súbor [LICENSE.md](LICENSE.md); záväzný je anglický text). Komerčné použitie nie je dovolené bez povolenia autora. Šíri sa bez akejkoľvek záruky. Verzie do 1.8.27 zostávajú pod licenciou GNU GPL-3.0. Upozornenie a súčasti tretích strán: [NOTICE.md](NOTICE.md).

## Podporte projekt
YA-MS je zadarmo. Ak vám je užitočný, môžete mi kúpiť kávu na **[Ko-fi](https://ko-fi.com/ic8tem)**.
