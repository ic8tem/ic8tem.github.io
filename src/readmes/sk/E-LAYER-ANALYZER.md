<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analýza druhov šírenia VKV, na ktorých sa podieľa vrstva E: sporadická vrstva E (aj viacskokové a interkontinentálne šírenie), FAI, meteor scatter (so zabudovaným programom YA-MS) a rádiová polárna žiara (aurora).
Autor: Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, rovnaký vzhľad ako YA-MS.
Žiadne údaje v AppData: všetko zostáva v priečinku `data` vedľa programu.

## Distribúcie a aktualizácie

| Systém | Balík (stránka Releases) | Automatická aktualizácia |
|---|---|---|
| Windows 10 a 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` alebo prenosné zipy | áno |
| Windows 7 SP1, 8 a 8.1 (64 a 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` alebo prenosné zipy `-win7-...` | áno |
| Mac Apple Silicon a Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` alebo `-app.zip` | áno |
| Akýkoľvek Linux x86_64 a aarch64 | `.AppImage` alebo `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | áno |
| Raspberry Pi OS 64 a 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | áno |
| Alpine Linux (musl) x86_64 a aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | áno |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nie**: nainštalujte nový `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nie**: nainštalujte nový `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nie**: nainštalujte nový balík |
| Slackware x86_64 a ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nie**: `upgradepkg` s novým balíkom |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimentálne, netestované**) | áno, ak sa program spustí |

Automatické tiché aktualizácie fungujú pri každom balíku **okrem balíkov systémových správcov balíkov** (`.deb`, `.rpm`, Arch, Slackware): tam program oznámi novú verziu, ktorú nainštalujete novým balíkom ako prvýkrát.
Verzie pre Linux i686 (32-bitové PC) a OpenBSD neexistujú, pretože .NET pre tieto systémy neexistuje.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Karta | Obsah |
|---|---|
| SPORADIC-E | azimutálna mapa (jeden skok alebo maximálna vzdialenosť) alebo pravouhlá mapa, spoty s prvými skokmi oboch staníc, oblaky Es na štvorcoch Maidenhead, tabuľka skokov od IK3XTV, pravidlo pre 144 MHz |
| BENCHMARK Es | celý ADIF denník (aj iných staníc): QSO podľa dňa a hodiny, skip podľa sektora, foEs, kontrola viacskokového šírenia, pohyb oblakov |
| IONOSONDES | foEs, foF2 a MUF(D) naživo z ionosond GIRO (každých 15 minút), 24-hodinový graf, MUF sporadickej vrstvy E na 1000-2400 km s pásmami, ktoré sa otvárajú, porovnanie s foEs odvodenou zo spotov |
| Es CLOUDS OVER TIME | oblaky Es krok za krokom (5-15 minút) na bunkách 1-4°, minimálna foEs a NmE metódou Chartier 2022, zo spotov relácie, z ADIF denníka alebo CSV spotov |
| Viacskokové reťazce na 50 MHz | v rámci SPORADIC-E, Prekurzory viacskokového šírenia: prvý a posledný krátky skok s MUF okolo 50 MHz a stredné skoky (podmienky IC8TEM), reťazce z vášho QTH, koridory po celom svete a «nájdi oblak» (len tam, kde sú stanice), projekcia vlastného signálu (ružové bodky), upozornenie hore, kontrola v BENCHMARK 50 MHz s CSV spotmi; rovnaký dvojitý skok do približne 4700 km (skoky «2 =», ITU-R P.534-6) |
| FAI | stopa rozptylu bodov rozptylu pre dvojicu staníc a krivky izoodrazu (IGRF-14) |
| METEOR SCATTER | kompletný YA-MS (najnovšia verzia) |
| AURORA | ovál OVATION, Kp, slnečný vietor (NOAA SWPC), stopa auroválneho rozptylu a izoodraz, spoty <AU>/<AUR> s výpočtom |
| DATA COLLECTION | 3 telnetové relácie (cluster podľa vlastného výberu, RBN, cluster DM4X s PSKReporter), PSKReporter MQTT, WSJT-X UDP, zozbierané spoty, archív CALL3 |
| SETTINGS | všeobecné voľby (stanica, jazyk, farby, písmo, kontinent, čas, aktualizácie) a triedenie spotov medzi kartami, s filtrami a jednoriadkovým testom |
| ADIF LOG | urobené a potvrdené štvorce, pásmo po pásme od 28 MHz vyššie |
| SOURCES | zdroje citované programom |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | vzorce a voľby výpočtu, podrobná používateľská príručka, technická správa o zvolených riešeniach (exportovateľné do Wordu) |
| HOP TABLE | koľko skokov je potrebných na 50 MHz od 500 do 12000 km (po 100 km), s foEs každého skoku a zdrojmi (exportovateľné do Wordu) |

Hlavné zdroje: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabuľka skokov Es od F. Egano IK3XTV.

## Zostavenie
Inštalátory vytvára GitHub Actions (`.github/workflows/build.yml`) pri každej aktualizácii vetvy `release`
(verzia zo súboru `VERSION`). Pri každom pushi do `main`: kontrolné zostavenie na Linuxe, záznam vo vetve `ci-log`
a snímky obrazovky kariet vo vetve `ci-screenshots`.
Lokálne: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; balíky pre Linux pomocou `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Dokumenty Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Poďakovanie
Za vývoj sporadickej vrstvy E na 50 MHz: Johan IW2DNI a Fabio IZ7NLJ.

## Licencia
E-LAYER ANALYZER je slobodný softvér: môžete ho šíriť a upravovať podľa podmienok GNU General Public License verzie 3 ([COPYING](COPYING)), rovnako ako YA-MS, ktorý program obsahuje. Šíri sa bez akejkoľvek záruky. Údaje externých zdrojov zostávajú majetkom príslušných inštitúcií a podliehajú ich vlastným podmienkam (napríklad údaje ionosond GIRO, CC BY-NC-SA 4.0, len na nekomerčné použitie); zoznam je na karte SOURCES.

### Kontrola licencie (23/11/2026)
- **Kód**: GNU GPL-3.0; `COPYING` je oficiálny, nezmenený text Free Software Foundation a GitHub licenciu rozpoznáva.
- **Zahrnuté knižnice**: Avalonia 11.2.3 (MIT), písmo Inter (SIL Open Font License 1.1), runtime .NET (MIT): všetky kompatibilné s GPL-3.0.
- **Údaje zahrnuté v balíku**: koeficienty IGRF-14 (IAGA, šírené NOAA NCEI ako vládny materiál nepodliehajúci autorskému právu); JTDX `call3.txt` (archív značka → lokátor, zdroj [21]).
- **Údaje sťahované počas behu programu** (nie sú súčasťou balíka): Natural Earth (public domain); NOAA SWPC (údaje vlády USA, public domain); ionosondy GIRO (CC BY-NC-SA 4.0, len na nekomerčné použitie); APRS-IS iba na čítanie, bez hesla a bez odosielania paketov; verejné spoty z DX clusterov, RBN a PSKReporter. Archív spotov zostáva v počítači používateľa.

## Podporte projekt
E-LAYER ANALYZER je zadarmo. Ak vám je užitočný, môžete mi kúpiť kávu na **[Ko-fi](https://ko-fi.com/ic8tem)**.
