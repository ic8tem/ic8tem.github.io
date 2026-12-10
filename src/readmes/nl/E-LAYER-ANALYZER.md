<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analyse van de VHF-propagatievormen waarbij de E-laag betrokken is: sporadische E (ook multi-hop en intercontinentaal), FAI, meteor scatter (met het programma YA-MS ingebouwd) en radio-aurora.
Door Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, zelfde uiterlijk als YA-MS.
Geen gegevens in AppData: alles blijft in de map `data` naast het programma.

## Distributies en updates

| Systeem | Pakket (pagina Releases) | Automatische update |
|---|---|---|
| Windows 10 en 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` of de draagbare zips | ja |
| Windows 7 SP1, 8 en 8.1 (64 en 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` of de draagbare zips `-win7-...` | ja |
| Mac Apple Silicon en Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` of `-app.zip` | ja |
| Elke Linux x86_64 en aarch64 | `.AppImage` of `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ja |
| Raspberry Pi OS 64 en 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ja |
| Alpine Linux (musl) x86_64 en aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ja |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nee**: installeer de nieuwe `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nee**: installeer de nieuwe `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nee**: installeer het nieuwe pakket |
| Slackware x86_64 en ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nee**: `upgradepkg` met het nieuwe pakket |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimenteel, niet getest**) | ja, als het programma start |

Automatische, stille updates werken met elk pakket **behalve die van de systeempakketbeheerders** (`.deb`, `.rpm`, Arch, Slackware): daar meldt het programma de nieuwe versie, die u installeert met het nieuwe pakket, net als de eerste keer.
Er zijn geen versies voor Linux i686 (32-bit-pc's) en OpenBSD, omdat .NET voor die systemen niet bestaat.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Tabblad | Inhoud |
|---|---|
| SPORADIC-E | azimutale kaart (enkele hop of maximale afstand) of rechthoekige kaart, spots met de eerste hops van beide stations, Es-wolken op de Maidenhead-vakken, de hoptabel van IK3XTV, 144 MHz-regel |
| BENCHMARK Es | een volledig ADIF-log (ook van andere stations): QSO's per dag en uur, skip per sector, foEs, multi-hopcontrole, beweging van de wolken |
| IONOSONDES | foEs, foF2 en MUF(D) live van de GIRO-ionosondes (elke 15 minuten), 24-uursgrafiek, sporadische-E-MUF op 1000-2400 km met de banden die opengaan, vergelijking met de uit de spots afgeleide foEs |
| Es CLOUDS OVER TIME | Es-wolken stap voor stap (5-15 minuten) op cellen van 1-4°, minimale foEs en NmE met de methode Chartier 2022, uit sessiespots, een ADIF-log of CSV-spots |
| 50 MHz multi-hop chains | binnen SPORADIC-E, Multi-hop-voorlopers: eerste en laatste korte hop met een MUF rond 50 MHz en centrale hops (voorwaarden van IC8TEM), ketens vanaf uw QTH, corridors over de hele wereld en «vind de wolk» (alleen waar stations zijn), projectie van uw eigen signaal (roze punten), waarschuwing bovenaan, controle in de 50 MHz-BENCHMARK met CSV-spots; gelijke dubbele hop tot ongeveer 4700 km («2 =»-hops, ITU-R P.534-6) |
| FAI | scatterspoor van de scatterpunten voor een stationspaar en iso-reflectiecurven (IGRF-14) |
| METEOR SCATTER | de volledige YA-MS (nieuwste versie) |
| AURORA | OVATION-ovaal, Kp, zonnewind (NOAA SWPC), auroraal scatterspoor en iso-reflectie, <AU>/<AUR>-spots met de berekening |
| DATA COLLECTION | 3 telnetsessies (cluster naar keuze, RBN, DM4X-cluster met PSKReporter), PSKReporter MQTT, WSJT-X UDP, verzamelde spots, CALL3-archief |
| SETTINGS | algemene opties (station, taal, kleuren, lettertype, continent, tijd, updates) en verdeling van de spots over de tabbladen, met de filters en een test op één regel |
| ADIF LOG | gewerkte en bevestigde vakken, band voor band vanaf 28 MHz |
| SOURCES | door het programma geciteerde bronnen |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formules en rekenkeuzes, uitgebreide gebruikershandleiding, technisch rapport over de keuzes (exporteerbaar naar Word) |
| HOP TABLE | hoeveel hops er op 50 MHz nodig zijn van 500 tot 12000 km (stappen van 100 km), met de foEs van elke hop en de bronnen (exporteerbaar naar Word) |

Belangrijkste bronnen: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es-hoptabel van F. Egano IK3XTV.

## Compileren
De installatieprogramma's worden door GitHub Actions (`.github/workflows/build.yml`) gemaakt bij elke update van de branch `release`
(versie uit het bestand `VERSION`). Bij elke push naar `main`: controlebuild op Linux, log op de branch `ci-log`
en schermafbeeldingen van de tabbladen op de branch `ci-screenshots`.
Lokaal: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-pakketten met `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word-documenten: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Dank
Voor de ontwikkeling van sporadische E op 50 MHz: Johan IW2DNI en Fabio IZ7NLJ.

## Licentie
E-LAYER ANALYZER is vrije software: u mag het verspreiden en wijzigen onder de voorwaarden van de GNU General Public License versie 3 ([COPYING](COPYING)), dezelfde als YA-MS, dat in het programma is opgenomen. Het wordt verspreid zonder enige garantie. De gegevens van externe bronnen blijven eigendom van de respectieve instanties, onder hun eigen voorwaarden (bijvoorbeeld de GIRO-ionosondegegevens, CC BY-NC-SA 4.0, alleen niet-commercieel gebruik); de lijst staat in het tabblad SOURCES.

### Licentiecontrole (23/11/2026)
- **Code**: GNU GPL-3.0; `COPYING` is de officiële, ongewijzigde tekst van de Free Software Foundation, en GitHub herkent de licentie.
- **Meegeleverde bibliotheken**: Avalonia 11.2.3 (MIT), lettertype Inter (SIL Open Font License 1.1), .NET-runtime (MIT): alle compatibel met GPL-3.0.
- **Gegevens in het pakket**: IGRF-14-coëfficiënten (IAGA, verspreid door NOAA NCEI als overheidsmateriaal dat niet onder auteursrecht valt); JTDX `call3.txt` (archief roepnaam → locator, bron [21]).
- **Gegevens die tijdens het draaien van het programma worden gedownload** (niet in het pakket): Natural Earth (publiek domein); NOAA SWPC (Amerikaanse overheidsgegevens, publiek domein); GIRO-ionosondes (CC BY-NC-SA 4.0, alleen niet-commercieel gebruik); APRS-IS alleen-lezen, zonder wachtwoord en zonder pakketten te verzenden; openbare spots van DX-cluster, RBN en PSKReporter. Het spotarchief blijft op de computer van de gebruiker.

## Steun het project
E-LAYER ANALYZER is gratis. Als u het nuttig vindt, kunt u me een kop koffie trakteren op **[Ko-fi](https://ko-fi.com/ic8tem)**.
