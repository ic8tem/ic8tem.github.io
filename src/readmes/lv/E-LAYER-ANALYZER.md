<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – to VHF izplatīšanās veidu analīze, kuros piedalās E slānis: sporādiskais E (arī daudzlēcienu un starpkontinentālais), FAI, meteor scatter (ar iebūvētu programmu YA-MS) un radio aurora.
Autors: Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, tāds pats izskats kā YA-MS.
Nekādu datu AppData: viss paliek mapē `data` blakus programmai.

## Distribūcijas un atjauninājumi

| Sistēma | Pakotne (lapa Releases) | Automātiska atjaunināšana |
|---|---|---|
| Windows 10 un 11: 64 bitu, 32 bitu, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` vai portatīvie zip | jā |
| Windows 7 SP1, 8 un 8.1 (64 un 32 bitu, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` vai portatīvie zip `-win7-...` | jā |
| Mac Apple Silicon un Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` vai `-app.zip` | jā |
| Jebkurš Linux x86_64 un aarch64 | `.AppImage` vai `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | jā |
| Raspberry Pi OS 64 un 32 bitu, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | jā |
| Alpine Linux (musl) x86_64 un aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | jā |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nē**: instalējiet jauno `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nē**: instalējiet jauno `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nē**: instalējiet jauno pakotni |
| Slackware x86_64 un ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nē**: `upgradepkg` ar jauno pakotni |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimentāls, nav testēts**) | jā, ja programma startē |

Automātiskā, klusā atjaunināšana darbojas ar visām pakotnēm, **izņemot sistēmas pakotņu pārvaldnieku pakotnes** (`.deb`, `.rpm`, Arch, Slackware): tur programma paziņo par jauno versiju, kuru jūs instalējat ar jauno pakotni, tāpat kā pirmo reizi.
Nav versiju Linux i686 (32 bitu datoriem) un OpenBSD, jo šīm sistēmām .NET nepastāv.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Cilne | Saturs |
|---|---|
| SPORADIC-E | azimutālā karte (viens lēciens vai maksimālais attālums) vai taisnstūra karte, spoti ar abu staciju pirmajiem lēcieniem, Es mākoņi uz Maidenhead kvadrātiem, IK3XTV lēcienu tabula, 144 MHz noteikums |
| BENCHMARK Es | vesels ADIF žurnāls (arī citu staciju): QSO pa dienām un stundām, skip pa sektoriem, foEs, daudzlēcienu pārbaude, mākoņu kustība |
| IONOSONDES | foEs, foF2 un MUF(D) reāllaikā no GIRO jonozondēm (ik pēc 15 minūtēm), 24 stundu grafiks, sporādiskā E MUF 1000-2400 km attālumā ar joslām, kas atveras, salīdzinājums ar foEs, kas iegūts no spotiem |
| Es CLOUDS OVER TIME | Es mākoņi soli pa solim (5-15 minūtes) 1-4° šūnās, minimālais foEs un NmE ar Chartier 2022 metodi, no sesijas spotiem, ADIF žurnāla vai CSV spotiem |
| 50 MHz daudzlēcienu ķēdes | cilnē SPORADIC-E, daudzlēcienu priekšvēstneši: pirmais un pēdējais īsais lēciens ar MUF ap 50 MHz un centrālie lēcieni (IC8TEM nosacījumi), ķēdes no jūsu QTH, koridori visā pasaulē un «atrast mākoni» (tikai tur, kur ir stacijas), sava signāla projekcija (rozā punkti), brīdinājums augšpusē, pārbaude 50 MHz BENCHMARK ar CSV spotiem; vienādi dubultie lēcieni līdz aptuveni 4700 km (lēcieni «2 =», ITU-R P.534-6) |
| FAI | izkliedes punktu izkliedes trase staciju pārim un izo-atstarošanas līknes (IGRF-14) |
| METEOR SCATTER | pilnā YA-MS (jaunākā versija) |
| AURORA | OVATION ovāls, Kp, Saules vējš (NOAA SWPC), auroras izkliedes trase un izo-atstarošana, <AU>/<AUR> spoti ar aprēķinu |
| DATA COLLECTION | 3 telnet sesijas (cluster pēc jūsu izvēles, RBN, DM4X cluster ar PSKReporter), PSKReporter MQTT, WSJT-X UDP, savāktie spoti, CALL3 arhīvs |
| SETTINGS | vispārīgās opcijas (stacija, valoda, krāsas, fonts, kontinents, laiks, atjauninājumi) un spotu šķirošana pa cilnēm, ar filtriem un vienas rindas testu |
| ADIF LOG | nostrādātie un apstiprinātie kvadrāti, pa joslām no 28 MHz uz augšu |
| SOURCES | programmā citētie avoti |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formulas un aprēķinu izvēles, detalizēta lietotāja rokasgrāmata, tehniskais ziņojums par izvēlēm (eksportējams uz Word) |
| HOP TABLE | cik lēcienu nepieciešams 50 MHz joslā no 500 līdz 12000 km (ar 100 km soli), ar katra lēciena foEs un avotiem (eksportējams uz Word) |

Galvenie avoti: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV Es lēcienu tabula.

## Kompilēšana
Instalētājus veido GitHub Actions (`.github/workflows/build.yml`) pie katra zara `release` atjauninājuma
(versija no faila `VERSION`). Pie katra push uz `main`: pārbaudes kompilācija uz Linux, žurnāls zarā `ci-log`
un ciļņu ekrānuzņēmumi zarā `ci-screenshots`.
Lokāli: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux pakotnes ar `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word dokumenti: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Pateicības
Par 50 MHz sporādiskā E izstrādi: Johan IW2DNI un Fabio IZ7NLJ.

## Licence
E-LAYER ANALYZER ir brīva programmatūra: to var izplatīt tālāk un modificēt saskaņā ar GNU General Public License 3. versijas noteikumiem ([COPYING](COPYING)), tāpat kā YA-MS, kuru programma satur. Tā tiek izplatīta bez jebkādām garantijām. Ārējo avotu dati paliek attiecīgo iestāžu īpašumā saskaņā ar to noteikumiem (piemēram, GIRO jonozondu dati, CC BY-NC-SA 4.0, tikai nekomerciālai izmantošanai); saraksts ir cilnē SOURCES.

### Licences pārbaude (23/11/2026)
- **Kods**: GNU GPL-3.0; `COPYING` ir oficiālais, nemainītais Free Software Foundation teksts, un GitHub licenci atpazīst.
- **Iekļautās bibliotēkas**: Avalonia 11.2.3 (MIT), fonts Inter (SIL Open Font License 1.1), .NET runtime (MIT): visas savietojamas ar GPL-3.0.
- **Pakotnē iekļautie dati**: IGRF-14 koeficienti (IAGA, izplata NOAA NCEI kā valsts materiālu, uz kuru neattiecas autortiesības); JTDX `call3.txt` (izsaukuma signāla → lokatora arhīvs, avots [21]).
- **Programmas darbības laikā lejupielādētie dati** (pakotnē nav iekļauti): Natural Earth (publiskais domēns); NOAA SWPC (ASV valdības dati, publiskais domēns); GIRO jonozondes (CC BY-NC-SA 4.0, tikai nekomerciālai izmantošanai); APRS-IS tikai lasīšanai, bez paroles un bez pakešu sūtīšanas; publisko DX cluster, RBN un PSKReporter spoti. Spotu arhīvs paliek lietotāja datorā.

## Atbalstiet projektu
E-LAYER ANALYZER ir bezmaksas. Ja tā jums noder, varat man nopirkt kafiju vietnē **[Ko-fi](https://ko-fi.com/ic8tem)**.
