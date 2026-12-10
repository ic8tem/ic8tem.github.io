<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – ontleding van die VHF-voortplantingsmodusse waarby die E-laag betrokke is: sporadiese E (ook multi-hop en interkontinentaal), FAI, meteor scatter (met die YA-MS-program ingebou) en radio-aurora.
Deur Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, dieselfde voorkoms as YA-MS.
Geen data in AppData nie: alles bly in die `data`-gids langs die program.

## Distribusies en opdaterings

| Stelsel | Pakket (Releases-bladsy) | Outomatiese opdatering |
|---|---|---|
| Windows 10 en 11: 64 bis, 32 bis, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` of die draagbare zips | ja |
| Windows 7 SP1, 8 en 8.1 (64 en 32 bis, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` of die draagbare zips `-win7-...` | ja |
| Mac Apple Silicon en Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` of `-app.zip` | ja |
| Enige Linux x86_64 en aarch64 | `.AppImage` of `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ja |
| Raspberry Pi OS 64 en 32 bis, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ja |
| Alpine Linux (musl) x86_64 en aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ja |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nee**: installeer die nuwe `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nee**: installeer die nuwe `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nee**: installeer die nuwe pakket |
| Slackware x86_64 en ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nee**: `upgradepkg` met die nuwe pakket |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimenteel, nie getoets nie**) | ja, as die program begin |

Outomatiese, stil opdaterings werk met elke pakket **behalwe dié van die stelsel se pakketbestuurders** (`.deb`, `.rpm`, Arch, Slackware): daar kondig die program die nuwe weergawe aan, wat jy met die nuwe pakket installeer, soos die eerste keer.
Daar is geen weergawes vir Linux i686 (32-bis-rekenaars) en OpenBSD nie, omdat .NET nie vir daardie stelsels bestaan nie.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Oortjie | Inhoud |
|---|---|
| SPORADIC-E | asimutale kaart (enkele hop of maksimum afstand) of reghoekige kaart, spots met die eerste hops van albei stasies, Es-wolke op die Maidenhead-vierkante, IK3XTV se hop-tabel, 144 MHz-reël |
| BENCHMARK Es | 'n hele ADIF-log (ook van ander stasies): QSO's per dag en uur, skip per sektor, foEs, multi-hop-kontrole, beweging van die wolke |
| IONOSONDES | foEs, foF2 en MUF(D) regstreeks van die GIRO-ionosondes (elke 15 minute), 24-uur-grafiek, sporadiese-E-MUF op 1000-2400 km met die bande wat oopgaan, vergelyking met die foEs afgelei uit die spots |
| Es CLOUDS OVER TIME | Es-wolke stap vir stap (5-15 minute) op selle van 1-4°, minimum foEs en NmE met die Chartier 2022-metode, uit sessie-spots, 'n ADIF-log of CSV-spots |
| 50 MHz multi-hop-kettings | binne SPORADIC-E, Multi-hop-voorlopers: eerste en laaste kort hop met 'n MUF van ongeveer 50 MHz en sentrale hops (IC8TEM se voorwaardes), kettings vanaf jou QTH, korridors oor die hele wêreld en «vind die wolk» (slegs waar daar stasies is), projeksie van jou eie sein (pienk kolletjies), waarskuwing bo-aan, kontrole in die 50 MHz-BENCHMARK met CSV-spots; gelyke dubbele hop tot ongeveer 4700 km («2 =»-hops, ITU-R P.534-6) |
| FAI | scatter-spoor van die verstrooiingspunte vir 'n paar stasies en iso-refleksiekurwes (IGRF-14) |
| METEOR SCATTER | die volledige YA-MS (nuutste weergawe) |
| AURORA | OVATION-ovaal, Kp, sonwind (NOAA SWPC), aurorale scatter-spoor en iso-refleksie, <AU>/<AUR>-spots met die berekening |
| DATA COLLECTION | 3 telnet-sessies (cluster van jou keuse, RBN, DM4X-cluster met PSKReporter), PSKReporter MQTT, WSJT-X UDP, ingesamelde spots, CALL3-argief |
| SETTINGS | algemene opsies (stasie, taal, kleure, lettertipe, kontinent, tyd, opdaterings) en sortering van die spots tussen die oortjies, met die filters en 'n eenreëltoets |
| ADIF LOG | gewerkte en bevestigde vierkante, band vir band vanaf 28 MHz en hoër |
| SOURCES | bronne wat deur die program aangehaal word |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formules en berekeningskeuses, gedetailleerde gebruikershandleiding, tegniese verslag oor die keuses (uitvoerbaar na Word) |
| HOP TABLE | hoeveel hops op 50 MHz nodig is van 500 tot 12000 km (stappe van 100 km), met die foEs van elke hop en die bronne (uitvoerbaar na Word) |

Hoofbronne: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es-hop-tabel deur F. Egano IK3XTV.

## Bou
Die installeerders word deur GitHub Actions (`.github/workflows/build.yml`) gemaak by elke opdatering van die `release`-tak
(weergawe uit die `VERSION`-lêer). By elke push na `main`: kontrolebou op Linux, log op die `ci-log`-tak
en skermkiekies van die oortjies op die `ci-screenshots`-tak.
Plaaslik: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-pakkette met `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word-dokumente: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Dankie
Vir die ontwikkeling van 50 MHz sporadiese E: Johan IW2DNI en Fabio IZ7NLJ.

## Lisensie
E-LAYER ANALYZER is vrye sagteware: jy kan dit herversprei en wysig onder die bepalings van die GNU General Public License weergawe 3 ([COPYING](COPYING)), dieselfde as YA-MS, wat die program bevat. Dit word sonder enige waarborg versprei. Die data van eksterne bronne bly die eiendom van hul onderskeie liggame, onder hul eie bepalings (byvoorbeeld die GIRO-ionosondedata, CC BY-NC-SA 4.0, slegs niekommersiële gebruik); die lys is in die SOURCES-oortjie.

### Lisensiekontrole (23/11/2026)
- **Kode**: GNU GPL-3.0; `COPYING` is die amptelike, onveranderde teks van die Free Software Foundation, en GitHub herken die lisensie.
- **Ingeslote biblioteke**: Avalonia 11.2.3 (MIT), Inter-lettertipe (SIL Open Font License 1.1), .NET runtime (MIT): almal versoenbaar met GPL-3.0.
- **Data ingesluit in die pakket**: IGRF-14-koëffisiënte (IAGA, versprei deur NOAA NCEI as regeringsmateriaal wat nie aan kopiereg onderhewig is nie); JTDX `call3.txt` (roepnaam → lokator-argief, bron [21]).
- **Data afgelaai terwyl die program loop** (nie in die pakket ingesluit nie): Natural Earth (publieke domein); NOAA SWPC (Amerikaanse regeringsdata, publieke domein); GIRO-ionosondes (CC BY-NC-SA 4.0, slegs niekommersiële gebruik); APRS-IS slegs-lees, sonder 'n wagwoord en sonder om pakkies te stuur; publieke DX cluster-, RBN- en PSKReporter-spots. Die spot-argief bly op die gebruiker se rekenaar.

## Ondersteun die projek
E-LAYER ANALYZER is gratis. As jy dit nuttig vind, kan jy vir my 'n koffie koop op **[Ko-fi](https://ko-fi.com/ic8tem)**.
