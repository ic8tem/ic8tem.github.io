<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analys av de VHF-utbredningsmoder som involverar E-skiktet: sporadiskt E (även multi-hop och interkontinentalt), FAI, meteor scatter (med programmet YA-MS inbyggt) och radionorrsken (aurora).
Av Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, samma utseende som YA-MS.
Inga data i AppData: allt stannar i mappen `data` bredvid programmet.

## Distributioner och uppdateringar

| System | Paket (sidan Releases) | Automatisk uppdatering |
|---|---|---|
| Windows 10 och 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` eller de portabla zip-filerna | ja |
| Windows 7 SP1, 8 och 8.1 (64 och 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` eller de portabla zip-filerna `-win7-...` | ja |
| Mac Apple Silicon och Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` eller `-app.zip` | ja |
| Valfri Linux x86_64 och aarch64 | `.AppImage` eller `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ja |
| Raspberry Pi OS 64 och 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ja |
| Alpine Linux (musl) x86_64 och aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ja |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nej**: installera den nya `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nej**: installera den nya `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nej**: installera det nya paketet |
| Slackware x86_64 och ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nej**: `upgradepkg` med det nya paketet |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimentellt, inte testat**) | ja, om programmet startar |

Automatiska, tysta uppdateringar fungerar med alla paket **utom systempakethanterarnas** (`.deb`, `.rpm`, Arch, Slackware): där meddelar programmet den nya versionen, som du installerar med det nya paketet, som första gången.
Det finns inga versioner för Linux i686 (32-bitars PC) och OpenBSD, eftersom .NET inte finns för de systemen.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Flik | Innehåll |
|---|---|
| SPORADIC-E | azimutalkarta (ett hopp eller maximalt avstånd) eller rektangulär karta, spots med de första hoppen för båda stationerna, Es-moln på Maidenhead-rutorna, IK3XTV:s hopptabell, 144 MHz-regeln |
| BENCHMARK Es | en hel ADIF-logg (även från andra stationer): QSO per dag och timme, skip per sektor, foEs, multi-hop-kontroll, molnens förflyttning |
| IONOSONDES | foEs, foF2 och MUF(D) i realtid från GIRO-jonosonderna (var 15:e minut), 24-timmarsdiagram, sporadiskt E-MUF vid 1000-2400 km med de band som öppnar, jämförelse med foEs härledd från spotsen |
| Es CLOUDS OVER TIME | Es-moln steg för steg (5-15 minuter) på celler om 1-4°, minsta foEs och NmE med metoden Chartier 2022, från sessionens spots, en ADIF-logg eller CSV-spots |
| 50 MHz multi-hop-kedjor | inne i SPORADIC-E, Multi-hop-förelöpare: första och sista korta hopp med en MUF runt 50 MHz och mellanliggande hopp (IC8TEM:s villkor), kedjor från ditt QTH, korridorer över hela världen och «hitta molnet» (bara där det finns stationer), projektion av din egen signal (rosa punkter), varning högst upp, kontroll i 50 MHz BENCHMARK med CSV-spots; lika dubbelhopp upp till cirka 4700 km («2 =»-hopp, ITU-R P.534-6) |
| FAI | spridningsspår för spridningspunkterna för ett stationspar och isoreflektionskurvor (IGRF-14) |
| METEOR SCATTER | hela YA-MS (senaste versionen) |
| AURORA | OVATION-ovalen, Kp, solvind (NOAA SWPC), auroral spridningsspår och isoreflektion, <AU>/<AUR>-spots med beräkningen |
| DATA COLLECTION | 3 telnet-sessioner (valfritt kluster, RBN, DM4X-klustret med PSKReporter), PSKReporter MQTT, WSJT-X UDP, insamlade spots, CALL3-arkiv |
| SETTINGS | allmänna alternativ (station, språk, färger, typsnitt, kontinent, tid, uppdateringar) och sortering av spotsen mellan flikarna, med filtren och ett test på en rad |
| ADIF LOG | körda och bekräftade rutor, band för band från 28 MHz och uppåt |
| SOURCES | källor som programmet citerar |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formler och beräkningsval, detaljerad användarmanual, teknisk rapport om valen (kan exporteras till Word) |
| HOP TABLE | hur många hopp som behövs på 50 MHz från 500 till 12000 km (steg om 100 km), med foEs för varje hopp och källorna (kan exporteras till Word) |

Huvudkällor: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es-hopptabell av F. Egano IK3XTV.

## Bygga
Installationsprogrammen skapas av GitHub Actions (`.github/workflows/build.yml`) vid varje uppdatering av grenen `release`
(version från filen `VERSION`). Vid varje push till `main`: kontrollbygge på Linux, logg på grenen `ci-log`
och skärmbilder av flikarna på grenen `ci-screenshots`.
Lokalt: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-paket med `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word-dokument: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Tack
För utvecklingen av sporadiskt E på 50 MHz: Johan IW2DNI och Fabio IZ7NLJ.

## Licens
E-LAYER ANALYZER är fri programvara: du kan distribuera den vidare och ändra den enligt villkoren i GNU General Public License version 3 ([COPYING](COPYING)), samma som YA-MS, som programmet innehåller. Den distribueras utan någon garanti. Data från externa källor förblir respektive organisations egendom, under deras egna villkor (till exempel GIRO-jonosondernas data, CC BY-NC-SA 4.0, endast icke-kommersiell användning); listan finns i fliken SOURCES.

### Licenskontroll (23/11/2026)
- **Kod**: GNU GPL-3.0; `COPYING` är Free Software Foundations officiella, oförändrade text, och GitHub känner igen licensen.
- **Inkluderade bibliotek**: Avalonia 11.2.3 (MIT), typsnittet Inter (SIL Open Font License 1.1), .NET runtime (MIT): alla kompatibla med GPL-3.0.
- **Data som ingår i paketet**: IGRF-14-koefficienter (IAGA, distribuerade av NOAA NCEI som statligt material som inte omfattas av upphovsrätt); JTDX `call3.txt` (arkiv anropssignal → lokator, källa [21]).
- **Data som laddas ner medan programmet körs** (ingår inte i paketet): Natural Earth (public domain); NOAA SWPC (amerikanska statens data, public domain); GIRO-jonosonder (CC BY-NC-SA 4.0, endast icke-kommersiell användning); APRS-IS endast läsning, utan lösenord och utan att skicka paket; offentliga spots från DX-kluster, RBN och PSKReporter. Spotarkivet stannar på användarens dator.

## Stöd projektet
E-LAYER ANALYZER är gratis. Om du tycker att det är användbart kan du bjuda mig på en kaffe via **[Ko-fi](https://ko-fi.com/ic8tem)**.
