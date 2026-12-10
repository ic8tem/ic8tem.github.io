<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – E-kihti hõlmavate VHF-levimoodide analüüs: sporaadiline E (ka mitmehüppeline ja mandritevaheline), FAI, meteor scatter (sisseehitatud programmiga YA-MS) ja raadioaurora.
Autor Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, sama välimus kui YA-MS-il.
AppData-s andmeid pole: kõik jääb programmi kõrval olevasse kausta `data`.

## Distributsioonid ja uuendused

| Süsteem | Pakett (leht Releases) | Automaatne uuendus |
|---|---|---|
| Windows 10 ja 11: 64-bitine, 32-bitine, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` või portatiivsed zipid | jah |
| Windows 7 SP1, 8 ja 8.1 (64- ja 32-bitine, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` või portatiivsed zipid `-win7-...` | jah |
| Mac Apple Silicon ja Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` või `-app.zip` | jah |
| Mis tahes Linux x86_64 ja aarch64 | `.AppImage` või `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | jah |
| Raspberry Pi OS 64- ja 32-bitine, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | jah |
| Alpine Linux (musl) x86_64 ja aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | jah |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **ei**: paigaldage uus `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **ei**: paigaldage uus `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **ei**: paigaldage uus pakett |
| Slackware x86_64 ja ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **ei**: `upgradepkg` uue paketiga |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimentaalne, testimata**) | jah, kui programm käivitub |

Automaatsed vaiksed uuendused töötavad kõigi pakettidega **välja arvatud süsteemsete paketihaldurite omad** (`.deb`, `.rpm`, Arch, Slackware): seal teatab programm uuest versioonist, mille paigaldate uue paketiga nagu esimesel korral.
Linux i686 (32-bitised PC-d) ja OpenBSD jaoks versioone pole, sest nende süsteemide jaoks .NET-i ei ole.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Vahekaart | Sisu |
|---|---|
| SPORADIC-E | asimutaalkaart (üks hüpe või maksimaalne kaugus) või ristkülikukaart, spotid mõlema jaama esimeste hüpetega, Es-pilved Maidenheadi ruutudel, IK3XTV hüpete tabel, 144 MHz reegel |
| BENCHMARK Es | terve ADIF-logi (ka teiste jaamade oma): QSO-d päeva ja tunni kaupa, skip sektori kaupa, foEs, mitmehüppelisuse kontroll, pilvede liikumine |
| IONOSONDES | foEs, foF2 ja MUF(D) reaalajas GIRO ionosondidelt (iga 15 minuti järel), 24 tunni graafik, sporaadilise E MUF 1000-2400 km juures koos avanevate aladega, võrdlus spottidest tuletatud foEs-iga |
| Es CLOUDS OVER TIME | Es-pilved samm-sammult (5-15 minutit) 1-4° lahtritel, minimaalne foEs ja NmE Chartier 2022 meetodiga, seansi spottidest, ADIF-logist või CSV-spottidest |
| 50 MHz mitmehüppelised ahelad | SPORADIC-E sees, mitmehüppelisuse eelkäijad: esimene ja viimane lühike hüpe MUF-iga umbes 50 MHz ja keskmised hüpped (IC8TEM-i tingimused), ahelad sinu QTH-st, koridorid üle kogu maailma ja «leia pilv» (ainult seal, kus on jaamu), oma signaali projektsioon (roosad punktid), hoiatus üleval, kontroll 50 MHz BENCHMARK-is CSV-spottidega; võrdne topelthüpe kuni umbes 4700 km («2 =» hüpped, ITU-R P.534-6) |
| FAI | hajumispunktide hajumisjälg jaamapaari jaoks ja isopeegelduskõverad (IGRF-14) |
| METEOR SCATTER | täielik YA-MS (viimane versioon) |
| AURORA | OVATION ovaal, Kp, päikesetuul (NOAA SWPC), auroraalse hajumise jälg ja isopeegeldus, <AU>/<AUR> spotid koos arvutusega |
| DATA COLLECTION | 3 telnet-seanssi (valitud klaster, RBN, DM4X klaster PSKReporteriga), PSKReporter MQTT, WSJT-X UDP, kogutud spotid, CALL3 arhiiv |
| SETTINGS | üldvalikud (jaam, keel, värvid, font, kontinent, aeg, uuendused) ja spottide sorteerimine vahekaartide vahel, filtrite ja üherealise testiga |
| ADIF LOG | töötatud ja kinnitatud ruudud, ala kaupa alates 28 MHz-st |
| SOURCES | programmis viidatud allikad |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | valemid ja arvutusvalikud, üksikasjalik kasutusjuhend, tehniline aruanne valikute kohta (eksporditav Wordi) |
| HOP TABLE | mitu hüpet on 50 MHz-l vaja 500 kuni 12000 km jaoks (100 km sammuga), iga hüppe foEs ja allikatega (eksporditav Wordi) |

Peamised allikad: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV Es-hüpete tabel.

## Kompileerimine
Paigaldajad toodab GitHub Actions (`.github/workflows/build.yml`) igal haru `release` uuendamisel
(versioon failist `VERSION`). Igal push'il harusse `main`: kontrollkompileerimine Linuxil, logi harus `ci-log`
ja vahekaartide ekraanipildid harus `ci-screenshots`.
Kohalikult: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linuxi paketid käskudega `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Wordi dokumendid: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Tänud
50 MHz sporaadilise E arendamise eest: Johan IW2DNI ja Fabio IZ7NLJ.

## Litsents
E-LAYER ANALYZER on vaba tarkvara: võite seda levitada ja muuta GNU General Public License versiooni 3 tingimustel ([COPYING](COPYING)), sama mis YA-MS-il, mida programm sisaldab. Seda levitatakse ilma igasuguse garantiita. Väliste allikate andmed jäävad vastavate asutuste omandisse nende enda tingimustel (näiteks GIRO ionosondide andmed, CC BY-NC-SA 4.0, ainult mitteäriliseks kasutuseks); nimekiri on vahekaardil SOURCES.

### Litsentsikontroll (23/11/2026)
- **Kood**: GNU GPL-3.0; `COPYING` on Free Software Foundationi ametlik, muutmata tekst ja GitHub tunneb litsentsi ära.
- **Kaasatud teegid**: Avalonia 11.2.3 (MIT), Inter font (SIL Open Font License 1.1), .NET runtime (MIT): kõik GPL-3.0-ga ühilduvad.
- **Paketis sisalduvad andmed**: IGRF-14 koefitsiendid (IAGA, levitab NOAA NCEI autoriõigusega kaitsmata valitsusmaterjalina); JTDX `call3.txt` (kutsung → lokaator arhiiv, allikas [21]).
- **Programmi töö ajal allalaaditavad andmed** (paketis ei sisaldu): Natural Earth (avalik omand); NOAA SWPC (USA valitsuse andmed, avalik omand); GIRO ionosondid (CC BY-NC-SA 4.0, ainult mitteäriliseks kasutuseks); APRS-IS ainult lugemiseks, ilma paroolita ja pakette saatmata; avalikud DX-klastri, RBN-i ja PSKReporteri spotid. Spottide arhiiv jääb kasutaja arvutisse.

## Toeta projekti
E-LAYER ANALYZER on tasuta. Kui see on sulle kasulik, võid mulle välja teha kohvi **[Ko-fi](https://ko-fi.com/ic8tem)** kaudu.
