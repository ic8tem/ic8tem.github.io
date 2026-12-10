<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analyse af de VHF-udbredelsesformer, der involverer E-laget: sporadisk E (også multi-hop og interkontinental), FAI, meteor scatter (med programmet YA-MS indbygget) og radio-aurora.
Af Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, samme udseende som YA-MS.
Ingen data i AppData: alt bliver i mappen `data` ved siden af programmet.

## Distributioner og opdateringer

| System | Pakke (siden Releases) | Automatisk opdatering |
|---|---|---|
| Windows 10 og 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` eller de portable zip-filer | ja |
| Windows 7 SP1, 8 og 8.1 (64 og 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` eller de portable zip-filer `-win7-...` | ja |
| Mac Apple Silicon og Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` eller `-app.zip` | ja |
| Enhver Linux x86_64 og aarch64 | `.AppImage` eller `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ja |
| Raspberry Pi OS 64 og 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ja |
| Alpine Linux (musl) x86_64 og aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ja |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nej**: installér den nye `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nej**: installér den nye `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nej**: installér den nye pakke |
| Slackware x86_64 og ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nej**: `upgradepkg` med den nye pakke |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimentel, ikke testet**) | ja, hvis programmet starter |

Automatiske, lydløse opdateringer fungerer med alle pakker **undtagen systemets pakkehåndteringers pakker** (`.deb`, `.rpm`, Arch, Slackware): dér annoncerer programmet den nye version, som du installerer med den nye pakke, ligesom første gang.
Der findes ingen versioner til Linux i686 (32-bit pc'er) og OpenBSD, fordi .NET ikke findes til disse systemer.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Fane | Indhold |
|---|---|
| SPORADIC-E | azimutalt kort (enkelt hop eller maksimal afstand) eller rektangulært kort, spots med begge stationers første hop, Es-skyer på Maidenhead-felterne, IK3XTV's hoptabel, 144 MHz-reglen |
| BENCHMARK Es | en hel ADIF-log (også fra andre stationer): QSO'er pr. dag og time, skip pr. sektor, foEs, multi-hop-kontrol, skyernes bevægelse |
| IONOSONDES | foEs, foF2 og MUF(D) live fra GIRO-ionosonderne (hvert 15. minut), 24-timers diagram, sporadisk-E MUF ved 1000-2400 km med de bånd, der åbner, sammenligning med foEs udledt af spots |
| Es CLOUDS OVER TIME | Es-skyer trin for trin (5-15 minutter) på 1-4°-celler, minimum foEs og NmE med Chartier 2022-metoden, ud fra sessionens spots, en ADIF-log eller CSV-spots |
| 50 MHz multi-hop-kæder | inde i SPORADIC-E, Multi-hop-forløbere: første og sidste korte hop med en MUF omkring 50 MHz og midterste hop (IC8TEM's betingelser), kæder fra dit QTH, korridorer over hele verden og «find skyen» (kun hvor der er stationer), projektion af dit eget signal (lyserøde prikker), advarsel øverst, kontrol i 50 MHz BENCHMARK med CSV-spots; lige dobbelthop op til ca. 4700 km («2 =»-hop, ITU-R P.534-6) |
| FAI | scatterspor af scatterpunkterne for et par stationer og iso-refleksionskurver (IGRF-14) |
| METEOR SCATTER | det komplette YA-MS (seneste version) |
| AURORA | OVATION-oval, Kp, solvind (NOAA SWPC), auroralt scatterspor og iso-refleksion, <AU>/<AUR>-spots med beregningen |
| DATA COLLECTION | 3 telnet-sessioner (cluster efter eget valg, RBN, DM4X-cluster med PSKReporter), PSKReporter MQTT, WSJT-X UDP, indsamlede spots, CALL3-arkiv |
| SETTINGS | generelle indstillinger (station, sprog, farver, skrifttype, kontinent, tid, opdateringer) og sortering af spots mellem fanerne, med filtrene og en test på én linje |
| ADIF LOG | kørte og bekræftede felter, bånd for bånd fra 28 MHz og op |
| SOURCES | kilder citeret af programmet |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formler og beregningsvalg, detaljeret brugermanual, teknisk rapport om valgene (kan eksporteres til Word) |
| HOP TABLE | hvor mange hop der kræves på 50 MHz fra 500 til 12000 km (trin på 100 km), med foEs for hvert hop og kilderne (kan eksporteres til Word) |

Hovedkilder: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es-hoptabel af F. Egano IK3XTV.

## Kompilering
Installationsfilerne produceres af GitHub Actions (`.github/workflows/build.yml`) ved hver opdatering af grenen `release`
(version fra filen `VERSION`). Ved hvert push til `main`: kontrolkompilering på Linux, log på grenen `ci-log`
og skærmbilleder af fanerne på grenen `ci-screenshots`.
Lokalt: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-pakker med `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word-dokumenter: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Tak
For udviklingen af 50 MHz sporadisk E: Johan IW2DNI og Fabio IZ7NLJ.

## Licens
E-LAYER ANALYZER er fri software: du kan videredistribuere og ændre det under betingelserne i GNU General Public License version 3 ([COPYING](COPYING)), den samme som YA-MS, som programmet indeholder. Det distribueres uden nogen form for garanti. Data fra eksterne kilder forbliver de respektive organisationers ejendom under deres egne vilkår (for eksempel GIRO-ionosondedata, CC BY-NC-SA 4.0, kun ikke-kommerciel brug); listen findes i fanen SOURCES.

### Licenskontrol (23/11/2026)
- **Kode**: GNU GPL-3.0; `COPYING` er Free Software Foundations officielle, uændrede tekst, og GitHub genkender licensen.
- **Inkluderede biblioteker**: Avalonia 11.2.3 (MIT), skrifttypen Inter (SIL Open Font License 1.1), .NET runtime (MIT): alle kompatible med GPL-3.0.
- **Data inkluderet i pakken**: IGRF-14-koefficienter (IAGA, distribueret af NOAA NCEI som offentligt materiale, der ikke er omfattet af ophavsret); JTDX `call3.txt` (arkiv kaldesignal → locator, kilde [21]).
- **Data downloadet mens programmet kører** (ikke inkluderet i pakken): Natural Earth (public domain); NOAA SWPC (amerikanske offentlige data, public domain); GIRO-ionosonder (CC BY-NC-SA 4.0, kun ikke-kommerciel brug); APRS-IS kun læsning, uden adgangskode og uden at sende pakker; offentlige spots fra DX cluster, RBN og PSKReporter. Spotarkivet bliver på brugerens computer.

## Støt projektet
E-LAYER ANALYZER er gratis. Hvis du finder det nyttigt, kan du give mig en kop kaffe på **[Ko-fi](https://ko-fi.com/ic8tem)**.
