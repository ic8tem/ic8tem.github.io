<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analyse av VHF-utbredelsesformene som involverer E-laget: sporadisk E (også multi-hop og interkontinental), FAI, meteor scatter (med programmet YA-MS innebygd) og radionordlys.
Av Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, samme utseende som YA-MS.
Ingen data i AppData: alt blir liggende i mappen `data` ved siden av programmet.

## Distribusjoner og oppdateringer

| System | Pakke (siden Releases) | Automatisk oppdatering |
|---|---|---|
| Windows 10 og 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` eller de portable zip-filene | ja |
| Windows 7 SP1, 8 og 8.1 (64 og 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` eller de portable zip-filene `-win7-...` | ja |
| Mac Apple Silicon og Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` eller `-app.zip` | ja |
| Alle Linux x86_64 og aarch64 | `.AppImage` eller `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ja |
| Raspberry Pi OS 64 og 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ja |
| Alpine Linux (musl) x86_64 og aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ja |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nei**: installer den nye `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nei**: installer den nye `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nei**: installer den nye pakken |
| Slackware x86_64 og ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nei**: `upgradepkg` med den nye pakken |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimentell, ikke testet**) | ja, hvis programmet starter |

Automatiske, stille oppdateringer fungerer med alle pakker **unntatt systemets pakkebehandlere** (`.deb`, `.rpm`, Arch, Slackware): der varsler programmet om den nye versjonen, som du installerer med den nye pakken, som første gang.
Det finnes ingen versjoner for Linux i686 (32-bits PC-er) og OpenBSD, fordi .NET ikke finnes for disse systemene.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Fane | Innhold |
|---|---|
| SPORADIC-E | asimutalt kart (enkelt hopp eller maksimal avstand) eller rektangulært kart, spotter med de første hoppene for begge stasjonene, Es-skyer på Maidenhead-rutene, hopptabellen til IK3XTV, 144 MHz-regel |
| BENCHMARK Es | en hel ADIF-logg (også fra andre stasjoner): QSO-er per dag og time, skip per sektor, foEs, multi-hop-kontroll, skyenes bevegelse |
| IONOSONDES | foEs, foF2 og MUF(D) i sanntid fra GIRO-ionosondene (hvert 15. minutt), 24-timers diagram, sporadisk E-MUF på 1000-2400 km med båndene som åpner, sammenligning med foEs utledet fra spottene |
| Es CLOUDS OVER TIME | Es-skyer trinn for trinn (5-15 minutter) på celler på 1-4°, minste foEs og NmE med Chartier 2022-metoden, fra spotter i økten, en ADIF-logg eller CSV-spotter |
| 50 MHz multi-hop-kjeder | inne i SPORADIC-E, Multi-hop-forløpere: første og siste korte hopp med en MUF rundt 50 MHz og midtre hopp (IC8TEMs betingelser), kjeder fra din QTH, korridorer over hele verden og «finn skyen» (bare der det finnes stasjoner), projeksjon av ditt eget signal (rosa prikker), varsel øverst, kontroll i 50 MHz BENCHMARK med CSV-spotter; likt dobbelthopp opp til ca. 4700 km («2 =»-hopp, ITU-R P.534-6) |
| FAI | spredningsspor for spredningspunktene for et stasjonspar og iso-refleksjonskurver (IGRF-14) |
| METEOR SCATTER | hele YA-MS (siste versjon) |
| AURORA | OVATION-oval, Kp, solvind (NOAA SWPC), nordlysspredningsspor og iso-refleksjon, <AU>/<AUR>-spotter med beregningen |
| DATA COLLECTION | 3 telnet-økter (valgfritt cluster, RBN, DM4X-cluster med PSKReporter), PSKReporter MQTT, WSJT-X UDP, innsamlede spotter, CALL3-arkiv |
| SETTINGS | generelle valg (stasjon, språk, farger, skrift, kontinent, tid, oppdateringer) og sortering av spottene mellom fanene, med filtrene og en test på én linje |
| ADIF LOG | kjørte og bekreftede ruter, bånd for bånd fra 28 MHz og oppover |
| SOURCES | kilder sitert av programmet |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formler og beregningsvalg, detaljert brukermanual, teknisk rapport om valgene (kan eksporteres til Word) |
| HOP TABLE | hvor mange hopp som trengs på 50 MHz fra 500 til 12000 km (trinn på 100 km), med foEs for hvert hopp og kildene (kan eksporteres til Word) |

Hovedkilder: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es-hopptabell av F. Egano IK3XTV.

## Bygging
Installasjonspakkene lages av GitHub Actions (`.github/workflows/build.yml`) ved hver oppdatering av grenen `release`
(versjon fra filen `VERSION`). Ved hver push til `main`: kontrollbygg på Linux, logg på grenen `ci-log`
og skjermbilder av fanene på grenen `ci-screenshots`.
Lokalt: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-pakker med `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word-dokumenter: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Takk
For utviklingen av 50 MHz sporadisk E: Johan IW2DNI og Fabio IZ7NLJ.

## Lisens
E-LAYER ANALYZER er fri programvare: du kan videredistribuere og endre den under vilkårene i GNU General Public License versjon 3 ([COPYING](COPYING)), den samme som YA-MS, som programmet inneholder. Den distribueres uten noen garanti. Data fra eksterne kilder forblir de respektive organenes eiendom, under deres egne vilkår (for eksempel GIRO-ionosondedataene, CC BY-NC-SA 4.0, kun ikke-kommersiell bruk); listen står i fanen SOURCES.

### Lisenskontroll (23/11/2026)
- **Kode**: GNU GPL-3.0; `COPYING` er den offisielle, uendrede teksten fra Free Software Foundation, og GitHub gjenkjenner lisensen.
- **Inkluderte biblioteker**: Avalonia 11.2.3 (MIT), skriften Inter (SIL Open Font License 1.1), .NET runtime (MIT): alle kompatible med GPL-3.0.
- **Data inkludert i pakken**: IGRF-14-koeffisienter (IAGA, distribuert av NOAA NCEI som offentlig materiale uten opphavsrett); JTDX `call3.txt` (arkiv kallesignal → lokator, kilde [21]).
- **Data lastet ned mens programmet kjører** (ikke inkludert i pakken): Natural Earth (public domain); NOAA SWPC (data fra amerikanske myndigheter, public domain); GIRO-ionosonder (CC BY-NC-SA 4.0, kun ikke-kommersiell bruk); APRS-IS kun lesing, uten passord og uten å sende pakker; offentlige spotter fra DX-cluster, RBN og PSKReporter. Spotarkivet blir liggende på brukerens datamaskin.

## Støtt prosjektet
E-LAYER ANALYZER er gratis. Hvis du synes det er nyttig, kan du spandere en kaffe på meg via **[Ko-fi](https://ko-fi.com/ic8tem)**.
