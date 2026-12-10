<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** počítá živě i jako předpověď účinnost meteorických rojů pro radioamatérská spojení **meteor scatter** (50–432 MHz): kde jsou radianty, které hot spoty použít, kdy trasa funguje nejlépe a kolik signálu dorazí.
Autor: Costantino Cerrotta IC8TEM. Zdarma, pro Windows, Linux, Raspberry Pi a Mac. Rozhraní v 37 jazycích (slovenština přidána 27/11/2026), wiki a příručky v 36.

![Výpočet předpovědi: pohled na oblohu, mapa trasy a hot spoty](docs/screenshots/readme/en-1.png)

## Co umí
- **Výpočet předpovědi**: pohled na oblohu s radianty, mapa trasy s Hot A / Hot B, lalok antény, zóny PREV a nejlepší směry; souhrnný pruh s účinností ve zvoleném okamžiku (datum a hodiny od −12 do +36 h).
- **Výpočet účinnosti** hodinu po hodině pro každý roj, ve srovnání se vzorcem DH9GCD, s připravenými nastaveními *Opatrné* (výchozí) a *Jako DJ5HG*.
- **Geometrie a útlum trasy**: útlum trasy (McKinley, ITU-R P.843) a výkonová bilance spoje s opatrnými hodnotami.
- **Živá data**: tok z meteorických radarů SKiYMET (Collm, Sodankylä) s odhadem na 50/144/432 MHz, radar GRAVES, sběr MS spotů z DX clusteru, Reverse Beacon Network a PSKReporter (i přes MQTT), živý provoz na mapě.
- **Technické dokumenty**: zdroje se srovnáním, výpočetní příručka a vysvětlení účinnosti se všemi rovnicemi.

![Výpočet účinnosti po hodinách](docs/screenshots/readme/en-2.png)

![Tok meteorického radaru](docs/screenshots/readme/en-3.png)

## Instalace
Ze stránky **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32bitový: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) nebo přenosný zip;
- **Linux**: `ya-ms_..._amd64.deb` nebo `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` nebo `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; aktualizace instalací nového balíčku);
- **FreeBSD amd64** (experimentální, neotestováno): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (viz `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` nebo 64- a 32bitový tar.gz;
- **Linux ARM** (např. Slackware ARM64, desky armv7l): `...-linux-arm64.tar.gz` nebo `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` nebo `...-mac-intel.dmg` (nebo app.zip). Pokud macOS zablokuje první spuštění: Nastavení systému > Soukromí a zabezpečení > **Přesto otevřít**. Na macOS 11-13: balíčky `...-mac-legacy-...` (.NET 8).
- **Mac s Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (instaluje do Aplikace/YA-MS);

Data zůstávají ve složce `data` vedle programu. Úplné pokyny ve **[wiki](https://github.com/ic8tem/YA-MS/wiki)** a v `LEGGIMI.txt`.

Od verze 1.8.0 YA-MS sám kontroluje na GitHubu novou verzi a aktualizuje se jedním kliknutím (tlačítko **Aktualizace** dole), přičemž zachová složku `data`; pokud chybí soubory programu, nabídne jejich opětovné stažení.

## Hlavní zdroj
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: jak se celý rok spojit s celou Evropou na VKV bez velkých prostředků). Ostatní zdroje jsou uvedeny v programu a ve wiki.

## Sestavení
Instalátory vytváří GitHub Actions (`.github/workflows/build.yml`) při každé aktualizaci větve `release` (verze ze souboru `VERSION`). Lokálně: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumenty ve všech jazycích se znovu sestavují pomocí `tools/build_documenti.sh`.

Data z radarů patří jejich vlastníkům (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licence
YA-MS je zdarma pro jakékoli nekomerční použití (osobní, radioamatérské, studijní a výzkumné, i školami, spolky a veřejnými institucemi) podle licence PolyForm Noncommercial License 1.0.0 (soubor [LICENSE.md](LICENSE.md); závazný je anglický text). Komerční použití není bez svolení autora dovoleno. Je šířen bez jakékoli záruky. Verze do 1.8.27 zůstávají pod GNU GPL-3.0. Upozornění a části třetích stran: [NOTICE.md](NOTICE.md).

## Podpořte projekt
YA-MS je zdarma. Pokud je pro vás užitečný, můžete mi koupit kávu na **[Ko-fi](https://ko-fi.com/ic8tem)**.
