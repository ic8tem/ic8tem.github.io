<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – VHF sklidimo būdų, susijusių su E sluoksniu, analizė: sporadinis E (taip pat daugiašuolis ir tarpkontinentinis), FAI, meteor scatter (su integruota programa YA-MS) ir radijo aurora.
Autorius – Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, tokia pati išvaizda kaip YA-MS.
Jokių duomenų AppData: viskas lieka aplanke `data` šalia programos.

## Distribucijos ir atnaujinimai

| Sistema | Paketas (puslapis Releases) | Automatinis atnaujinimas |
|---|---|---|
| Windows 10 ir 11: 64 bitų, 32 bitų, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` arba nešiojamieji zip | taip |
| Windows 7 SP1, 8 ir 8.1 (64 ir 32 bitų, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` arba nešiojamieji zip `-win7-...` | taip |
| Mac Apple Silicon ir Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` arba `-app.zip` | taip |
| Bet kuri Linux x86_64 ir aarch64 | `.AppImage` arba `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | taip |
| Raspberry Pi OS 64 ir 32 bitų, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | taip |
| Alpine Linux (musl) x86_64 ir aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | taip |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **ne**: įdiekite naują `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **ne**: įdiekite naują `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **ne**: įdiekite naują paketą |
| Slackware x86_64 ir ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **ne**: `upgradepkg` su nauju paketu |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimentinė, neišbandyta**) | taip, jei programa pasileidžia |

Automatiniai, tylūs atnaujinimai veikia su visais paketais, **išskyrus sistemos paketų tvarkyklių paketus** (`.deb`, `.rpm`, Arch, Slackware): ten programa praneša apie naują versiją, kurią įdiegiate nauju paketu, kaip ir pirmą kartą.
Versijų Linux i686 (32 bitų PC) ir OpenBSD nėra, nes šioms sistemoms .NET neegzistuoja.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Skirtukas | Turinys |
|---|---|
| SPORADIC-E | azimutinis žemėlapis (vienas šuolis arba didžiausias atstumas) arba stačiakampis žemėlapis, pranešimai (spots) su abiejų stočių pirmaisiais šuoliais, Es debesys Maidenhead kvadratuose, IK3XTV šuolių lentelė, 144 MHz taisyklė |
| BENCHMARK Es | visas ADIF žurnalas (taip pat kitų stočių): QSO pagal dieną ir valandą, praleidimo zona (skip) pagal sektorių, foEs, daugiašuolio sklidimo patikra, debesų judėjimas |
| IONOSONDES | foEs, foF2 ir MUF(D) realiuoju laiku iš GIRO jonozondų (kas 15 minučių), 24 valandų grafikas, sporadinio E MUF 1000-2400 km atstumu su atsiveriančiomis juostomis, palyginimas su iš pranešimų išvestu foEs |
| Es CLOUDS OVER TIME | Es debesys žingsnis po žingsnio (5-15 minučių) 1-4° langeliuose, minimalus foEs ir NmE Chartier 2022 metodu, iš seanso pranešimų, ADIF žurnalo ar CSV pranešimų |
| 50 MHz daugiašuolės grandinės | SPORADIC-E viduje, daugiašuolio sklidimo pirmtakai: pirmas ir paskutinis trumpas šuolis su MUF apie 50 MHz ir centriniai šuoliai (IC8TEM sąlygos), grandinės iš jūsų QTH, koridoriai visame pasaulyje ir «rasti debesį» (tik ten, kur yra stočių), jūsų paties signalo projekcija (rausvi taškai), įspėjimas viršuje, patikra 50 MHz BENCHMARK su CSV pranešimais; vienodas dvigubas šuolis iki maždaug 4700 km (šuoliai «2 =», ITU-R P.534-6) |
| FAI | sklaidos taškų pėdsakas stočių porai ir izoatspindžio kreivės (IGRF-14) |
| METEOR SCATTER | visa YA-MS (naujausia versija) |
| AURORA | OVATION ovalas, Kp, saulės vėjas (NOAA SWPC), auroros sklaidos pėdsakas ir izoatspindis, <AU>/<AUR> pranešimai su skaičiavimu |
| DATA COLLECTION | 3 telnet seansai (pasirinktas cluster, RBN, DM4X cluster su PSKReporter), PSKReporter MQTT, WSJT-X UDP, surinkti pranešimai, CALL3 archyvas |
| SETTINGS | bendrosios parinktys (stotis, kalba, spalvos, šriftas, žemynas, laikas, atnaujinimai) ir pranešimų paskirstymas tarp skirtukų, su filtrais ir vienos eilutės testu |
| ADIF LOG | dirbti ir patvirtinti kvadratai, kiekvienai juostai nuo 28 MHz ir aukščiau |
| SOURCES | programoje cituojami šaltiniai |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formulės ir skaičiavimo pasirinkimai, išsamus naudotojo vadovas, techninė ataskaita apie pasirinkimus (eksportuojama į Word) |
| HOP TABLE | kiek šuolių reikia 50 MHz juostoje nuo 500 iki 12000 km (100 km žingsniu), su kiekvieno šuolio foEs ir šaltiniais (eksportuojama į Word) |

Pagrindiniai šaltiniai: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV Es šuolių lentelė.

## Kompiliavimas
Diegimo paketus kuria GitHub Actions (`.github/workflows/build.yml`) kiekvieną kartą atnaujinus šaką `release`
(versija iš failo `VERSION`). Kiekvieną kartą siunčiant (push) į `main`: kompiliavimo patikra Linux sistemoje, žurnalas šakoje `ci-log`
ir skirtukų ekrano nuotraukos šakoje `ci-screenshots`.
Lokaliai: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux paketai su `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word dokumentai: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Padėkos
Už 50 MHz sporadinio E kūrimą: Johan IW2DNI ir Fabio IZ7NLJ.

## Licencija
E-LAYER ANALYZER yra laisvoji programinė įranga: galite ją platinti ir keisti pagal GNU General Public License 3 versijos sąlygas ([COPYING](COPYING)), tokias pačias kaip YA-MS, kurią programa apima. Platinama be jokių garantijų. Išorinių šaltinių duomenys lieka atitinkamų institucijų nuosavybe pagal jų pačių sąlygas (pavyzdžiui, GIRO jonozondų duomenys, CC BY-NC-SA 4.0, tik nekomerciniam naudojimui); sąrašas yra skirtuke SOURCES.

### Licencijų patikra (23/11/2026)
- **Kodas**: GNU GPL-3.0; `COPYING` yra oficialus, nepakeistas Free Software Foundation tekstas, ir GitHub atpažįsta licenciją.
- **Įtrauktos bibliotekos**: Avalonia 11.2.3 (MIT), šriftas Inter (SIL Open Font License 1.1), .NET runtime (MIT): visos suderinamos su GPL-3.0.
- **Pakete esantys duomenys**: IGRF-14 koeficientai (IAGA, platinami NOAA NCEI kaip autorių teisėmis nesaugoma valstybinė medžiaga); JTDX `call3.txt` (šaukinių → lokatorių archyvas, šaltinis [21]).
- **Programos veikimo metu atsisiunčiami duomenys** (į paketą neįtraukti): Natural Earth (viešasis domenas); NOAA SWPC (JAV vyriausybės duomenys, viešasis domenas); GIRO jonozondai (CC BY-NC-SA 4.0, tik nekomerciniam naudojimui); APRS-IS tik skaitymui, be slaptažodžio ir nesiunčiant paketų; viešų DX cluster, RBN ir PSKReporter pranešimai. Pranešimų archyvas lieka naudotojo kompiuteryje.

## Paremkite projektą
E-LAYER ANALYZER yra nemokama. Jei ji jums naudinga, galite nupirkti man kavos per **[Ko-fi](https://ko-fi.com/ic8tem)**.
