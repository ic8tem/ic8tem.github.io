<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** beräknar, i realtid och som prognos, effektiviteten hos meteorskurar för **meteor scatter**-förbindelser inom amatörradio (50–432 MHz): var radianterna står, vilka hot spots som ska användas, när förbindelsen fungerar bäst och hur mycket signal som kommer fram.
Av Costantino Cerrotta IC8TEM. Gratis, för Windows, Linux, Raspberry Pi och Mac. Gränssnitt på 37 språk (slovakiska tillagt 27/11/2026), wiki och manualer på 36.

![Prognosberäkning: himmelsvy, förbindelsekarta och hot spots](docs/screenshots/readme/en-1.png)

## Vad det gör
- **Prognosberäkning**: himmelsvy med radianterna, förbindelsekarta med Hot A / Hot B, antennlob, PREV-zoner och bästa riktningar; en sammanfattningsrad med effektiviteten vid vald tidpunkt (datum och timmar från −12 till +36 h).
- **Effektivitetsberäkning** timme för timme för varje skur, jämförd med DH9GCD-formeln, med de färdiga inställningarna *Försiktig* (standard) och *Som DJ5HG*.
- **Geometri och sträckdämpning**: sträckdämpning (McKinley, ITU-R P.843) och länkbudget med försiktiga värden.
- **Realtidsdata**: flöde från meteorradarerna SKiYMET (Collm, Sodankylä) med en uppskattning vid 50/144/432 MHz, GRAVES-radarn, insamling av MS-spots från DX-kluster, Reverse Beacon Network och PSKReporter (även MQTT), trafik i realtid på en karta.
- **Tekniska dokument**: källor med jämförelser, beräkningsmanual och förklaring av effektiviteten med alla ekvationer.

![Effektivitetsberäkning timme för timme](docs/screenshots/readme/en-2.png)

![Meteorradarflöde](docs/screenshots/readme/en-3.png)

## Installation
Från sidan **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) eller den portabla zip-filen;
- **Linux**: `ya-ms_..._amd64.deb` eller `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` eller `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; uppdatera genom att installera det nya paketet);
- **FreeBSD amd64** (experimentellt, otestat): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (se `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` eller tar.gz för 64 och 32 bitar;
- **Linux ARM** (t.ex. Slackware ARM64, armv7l-kort): `...-linux-arm64.tar.gz` eller `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` eller `...-mac-intel.dmg` (eller app.zip). Om macOS blockerar första starten: Systeminställningar > Integritet och säkerhet > **Öppna ändå**. På macOS 11-13: paketen `...-mac-legacy-...` (.NET 8).
- **Mac med Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installeras i Program/YA-MS);

Data stannar i mappen `data` bredvid programmet. Fullständiga instruktioner i **[wikin](https://github.com/ic8tem/YA-MS/wiki)** och i `LEGGIMI.txt`.

Från och med 1.8.0 kontrollerar YA-MS själv på GitHub om det finns en ny version och uppdaterar med ett klick (knappen **Uppdateringar** längst ner), med bibehållen `data`-mapp; om programfiler saknas erbjuder det att ladda ner dem igen.

## Huvudkälla
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: hur man når hela Europa på VHF året runt utan stora resurser). De övriga källorna anges i programmet och i wikin.

## Bygga
Installationsprogrammen skapas av GitHub Actions (`.github/workflows/build.yml`) varje gång grenen `release` uppdateras (version från filen `VERSION`). Lokalt: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumenten på alla språk byggs om med `tools/build_documenti.sh`.

Radardata tillhör sina ägare (Leipzigs universitet / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licens
YA-MS är kostnadsfritt för all icke-kommersiell användning (personlig, amatörradio, studier och forskning, även av skolor, föreningar och offentliga organ) under PolyForm Noncommercial License 1.0.0 (filen [LICENSE.md](LICENSE.md); den engelska texten gäller). Kommersiell användning är inte tillåten utan upphovsmannens tillstånd. Det distribueras utan någon garanti. Versioner till och med 1.8.27 förblir under GNU GPL-3.0. Meddelande och tredjepartsdelar: [NOTICE.md](NOTICE.md).

## Stöd projektet
YA-MS är gratis. Om du tycker att det är användbart kan du bjuda mig på en kaffe via **[Ko-fi](https://ko-fi.com/ic8tem)**.
