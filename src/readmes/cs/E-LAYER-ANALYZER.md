<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analýza druhů šíření na VKV, na nichž se podílí vrstva E: sporadická vrstva E (i vícenásobný skok a mezikontinentální), FAI, meteor scatter (se zabudovaným programem YA-MS) a radiová aurora.
Autor: Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, stejný vzhled jako YA-MS.
Žádná data v AppData: vše zůstává ve složce `data` vedle programu.

## Distribuce a aktualizace

| Systém | Balíček (stránka Releases) | Automatická aktualizace |
|---|---|---|
| Windows 10 a 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` nebo přenosné zipy | ano |
| Windows 7 SP1, 8 a 8.1 (64 a 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` nebo přenosné zipy `-win7-...` | ano |
| Mac Apple Silicon a Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` nebo `-app.zip` | ano |
| Jakýkoli Linux x86_64 a aarch64 | `.AppImage` nebo `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ano |
| Raspberry Pi OS 64 a 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ano |
| Alpine Linux (musl) x86_64 a aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ano |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **ne**: nainstalujte nový `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **ne**: nainstalujte nový `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **ne**: nainstalujte nový balíček |
| Slackware x86_64 a ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **ne**: `upgradepkg` s novým balíčkem |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimentální, neotestováno**) | ano, pokud se program spustí |

Automatické tiché aktualizace fungují u všech balíčků **kromě balíčků systémových správců balíčků** (`.deb`, `.rpm`, Arch, Slackware): tam program ohlásí novou verzi, kterou nainstalujete novým balíčkem, stejně jako poprvé.
Neexistují verze pro Linux i686 (32bitová PC) a OpenBSD, protože pro tyto systémy .NET neexistuje.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Záložka | Obsah |
|---|---|
| SPORADIC-E | azimutální mapa (jeden skok nebo maximální vzdálenost) nebo obdélníková mapa, spoty s prvními skoky obou stanic, oblaka Es na čtvercích Maidenhead, tabulka skoků IK3XTV, pravidlo pro 144 MHz |
| BENCHMARK Es | celý ADIF log (i jiných stanic): spojení podle dne a hodiny, skip podle sektoru, foEs, kontrola vícenásobného skoku, pohyb oblaků |
| IONOSONDES | foEs, foF2 a MUF(D) živě z ionosond GIRO (každých 15 minut), 24hodinový graf, MUF sporadické vrstvy E na 1000-2400 km s pásmy, která se otevírají, srovnání s foEs odvozenou ze spotů |
| Es CLOUDS OVER TIME | oblaka Es krok za krokem (5-15 minut) na buňkách 1-4°, minimální foEs a NmE metodou Chartier 2022, ze spotů relace, ADIF logu nebo spotů CSV |
| Řetězce vícenásobných skoků na 50 MHz | uvnitř SPORADIC-E, Prekurzory vícenásobného skoku: první a poslední krátký skok s MUF kolem 50 MHz a střední skoky (podmínky IC8TEM), řetězce z vašeho QTH, koridory po celém světě a «najdi oblak» (jen tam, kde jsou stanice), projekce vlastního signálu (růžové body), upozornění nahoře, kontrola v 50 MHz BENCHMARK se spoty CSV; rovnoměrný dvojitý skok do asi 4700 km (skoky «2 =», ITU-R P.534-6) |
| FAI | stopa rozptylu bodů rozptylu pro dvojici stanic a izoreflexní křivky (IGRF-14) |
| METEOR SCATTER | kompletní YA-MS (nejnovější verze) |
| AURORA | ovál OVATION, Kp, sluneční vítr (NOAA SWPC), stopa auroralního rozptylu a izoreflexe, spoty <AU>/<AUR> s výpočtem |
| DATA COLLECTION | 3 telnetové relace (cluster dle vašeho výběru, RBN, cluster DM4X s PSKReporter), PSKReporter MQTT, WSJT-X UDP, sebrané spoty, archiv CALL3 |
| SETTINGS | obecné volby (stanice, jazyk, barvy, písmo, kontinent, čas, aktualizace) a třídění spotů mezi záložkami, s filtry a jednořádkovým testem |
| ADIF LOG | pracované a potvrzené čtverce, pásmo po pásmu od 28 MHz výše |
| SOURCES | zdroje citované programem |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | vzorce a volby výpočtu, podrobná uživatelská příručka, technická zpráva o zvolených řešeních (exportovatelná do Wordu) |
| HOP TABLE | kolik skoků je potřeba na 50 MHz od 500 do 12000 km (po 100 km), s foEs každého skoku a zdroji (exportovatelná do Wordu) |

Hlavní zdroje: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabulka skoků Es od F. Egano IK3XTV.

## Sestavení
Instalátory vytváří GitHub Actions (`.github/workflows/build.yml`) při každé aktualizaci větve `release`
(verze ze souboru `VERSION`). Při každém push do `main`: kontrolní sestavení na Linuxu, log ve větvi `ci-log`
a snímky záložek ve větvi `ci-screenshots`.
Lokálně: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; linuxové balíčky pomocí `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Dokumenty Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Poděkování
Za vývoj sporadické vrstvy E na 50 MHz: Johan IW2DNI a Fabio IZ7NLJ.

## Licence
E-LAYER ANALYZER je svobodný software: můžete jej šířit a upravovat za podmínek GNU General Public License verze 3 ([COPYING](COPYING)), stejně jako YA-MS, který program obsahuje. Je šířen bez jakékoli záruky. Data z externích zdrojů zůstávají majetkem příslušných institucí a podléhají jejich vlastním podmínkám (například data z ionosond GIRO, CC BY-NC-SA 4.0, pouze pro nekomerční použití); seznam je na záložce SOURCES.

### Kontrola licence (23/11/2026)
- **Kód**: GNU GPL-3.0; `COPYING` je oficiální, nezměněný text Free Software Foundation a GitHub licenci rozpoznává.
- **Přiložené knihovny**: Avalonia 11.2.3 (MIT), písmo Inter (SIL Open Font License 1.1), běhové prostředí .NET (MIT): vše kompatibilní s GPL-3.0.
- **Data přiložená v balíčku**: koeficienty IGRF-14 (IAGA, šířené NOAA NCEI jako vládní materiál nepodléhající autorskému právu); JTDX `call3.txt` (archiv značka → lokátor, zdroj [21]).
- **Data stahovaná za běhu programu** (nejsou součástí balíčku): Natural Earth (volné dílo); NOAA SWPC (data vlády USA, volné dílo); ionosondy GIRO (CC BY-NC-SA 4.0, pouze nekomerční použití); APRS-IS pouze pro čtení, bez hesla a bez odesílání paketů; veřejné spoty z DX clusteru, RBN a PSKReporter. Archiv spotů zůstává v počítači uživatele.

## Podpořte projekt
E-LAYER ANALYZER je zdarma. Pokud je pro vás užitečný, můžete mi koupit kávu na **[Ko-fi](https://ko-fi.com/ic8tem)**.
