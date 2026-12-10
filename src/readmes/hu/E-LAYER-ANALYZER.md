<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – az E-réteget érintő VHF terjedési módok elemzése: sporadikus E (többugrásos és interkontinentális is), FAI, meteor scatter (beépített YA-MS programmal) és rádióaurora.
Készítette: Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, a YA-MS-sel azonos megjelenés.
Nincs adat az AppData-ban: minden a program melletti `data` mappában marad.

## Disztribúciók és frissítések

| Rendszer | Csomag (Releases oldal) | Automatikus frissítés |
|---|---|---|
| Windows 10 és 11: 64 bites, 32 bites, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` vagy a hordozható zipek | igen |
| Windows 7 SP1, 8 és 8.1 (64 és 32 bites, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` vagy a hordozható `-win7-...` zipek | igen |
| Mac Apple Silicon és Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` vagy `-app.zip` | igen |
| Bármely Linux x86_64 és aarch64 | `.AppImage` vagy `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | igen |
| Raspberry Pi OS 64 és 32 bites, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | igen |
| Alpine Linux (musl) x86_64 és aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | igen |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nem**: telepítsd az új `.deb`-et |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nem**: telepítsd az új `.rpm`-et |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nem**: telepítsd az új csomagot |
| Slackware x86_64 és ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nem**: `upgradepkg` az új csomaggal |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**kísérleti, nem tesztelt**) | igen, ha a program elindul |

Az automatikus, csendes frissítés minden csomaggal működik, **kivéve a rendszer csomagkezelőinek csomagjait** (`.deb`, `.rpm`, Arch, Slackware): ezeknél a program jelzi az új verziót, amelyet az új csomaggal telepítesz, ugyanúgy, mint először.
Linux i686 (32 bites PC-k) és OpenBSD verzió nincs, mert ezekre a rendszerekre nem létezik .NET.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Fül | Tartalom |
|---|---|
| SPORADIC-E | azimutális térkép (egy ugrás vagy maximális távolság) vagy téglalap alakú térkép, spotok mindkét állomás első ugrásaival, Es-felhők a Maidenhead-négyzeteken, IK3XTV ugrástáblázata, 144 MHz-es szabály |
| BENCHMARK Es | egy teljes ADIF log (más állomásoké is): QSO-k napok és órák szerint, skip szektoronként, foEs, többugrásos ellenőrzés, a felhők mozgása |
| IONOSZONDÁK | foEs, foF2 és MUF(D) élőben a GIRO ionoszondákról (15 percenként), 24 órás grafikon, sporadikus E MUF 1000-2400 km-en a megnyíló sávokkal, összevetés a spotokból származtatott foEs-sel |
| Es-FELHŐK AZ IDŐBEN | Es-felhők lépésenként (5-15 perc) 1-4°-os cellákon, minimális foEs és NmE a Chartier 2022 módszerrel, a munkamenet spotjaiból, ADIF logból vagy CSV spotokból |
| 50 MHz-es többugrásos láncok | a SPORADIC-E fülön belül, Többugrásos előfutárok: első és utolsó rövid ugrás 50 MHz körüli MUF-fal és középső ugrások (IC8TEM feltételei), láncok a saját QTH-ból, korridorok az egész világon és «keresd a felhőt» (csak ahol vannak állomások), a saját jel vetülete (rózsaszín pontok), figyelmeztetés felül, ellenőrzés az 50 MHz-es BENCHMARK-ban CSV spotokkal; egyenlő kettős ugrás kb. 4700 km-ig («2 =» ugrások, ITU-R P.534-6) |
| FAI | a szórási pontok szórási nyoma egy állomáspárra és izoreflexiós görbék (IGRF-14) |
| METEOR SCATTER | a teljes YA-MS (legújabb verzió) |
| AURORA | OVATION ovális, Kp, napszél (NOAA SWPC), aurorális szórási nyom és izoreflexió, <AU>/<AUR> spotok a számítással |
| ADATGYŰJTÉS | 3 telnet munkamenet (választható cluster, RBN, DM4X cluster PSKReporterrel), PSKReporter MQTT, WSJT-X UDP, gyűjtött spotok, CALL3 archívum |
| BEÁLLÍTÁSOK | általános opciók (állomás, nyelv, színek, betűtípus, kontinens, idő, frissítések) és a spotok fülek közötti szétválogatása, szűrőkkel és egysoros teszttel |
| ADIF LOG | dolgozott és visszaigazolt négyzetek, sávonként 28 MHz-től felfelé |
| FORRÁSOK | a program által idézett források |
| SZÁMÍTÁSI DÖNTÉSEK ÖSSZEFOGLALÓJA / FELHASZNÁLÓI KÉZIKÖNYV / MŰSZAKI JELENTÉS | képletek és számítási döntések, részletes felhasználói kézikönyv, műszaki jelentés a döntésekről (Wordbe exportálható) |
| UGRÁSTÁBLÁZAT | hány ugrás kell 50 MHz-en 500 és 12000 km között (100 km-es lépésekben), az egyes ugrások foEs-ével és a forrásokkal (Wordbe exportálható) |

Fő források: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV Es-ugrástáblázata.

## Fordítás
A telepítőket a GitHub Actions készíti (`.github/workflows/build.yml`) a `release` ág minden frissítésekor
(a verzió a `VERSION` fájlból). Minden `main`-re történő push esetén: ellenőrző fordítás Linuxon, napló a `ci-log` ágon
és a fülek képernyőképei a `ci-screenshots` ágon.
Helyben: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-csomagok az `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh` szkriptekkel.
Word-dokumentumok: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Köszönet
Az 50 MHz-es sporadikus E fejlesztéséhez: Johan IW2DNI és Fabio IZ7NLJ.

## Licenc
Az E-LAYER ANALYZER szabad szoftver: terjesztheted és módosíthatod a GNU General Public License 3. verziójának feltételei szerint ([COPYING](COPYING)), ugyanúgy, mint a YA-MS-t, amelyet a program tartalmaz. Mindenféle garancia nélkül terjesztjük. A külső források adatai a megfelelő intézmények tulajdonában maradnak, saját feltételeik szerint (például a GIRO ionoszonda-adatok, CC BY-NC-SA 4.0, kizárólag nem kereskedelmi felhasználásra); a lista a FORRÁSOK fülön található.

### Licencellenőrzés (2026.11.23.)
- **Kód**: GNU GPL-3.0; a `COPYING` a Free Software Foundation hivatalos, változatlan szövege, és a GitHub felismeri a licencet.
- **Mellékelt könyvtárak**: Avalonia 11.2.3 (MIT), Inter betűtípus (SIL Open Font License 1.1), .NET runtime (MIT): mind kompatibilis a GPL-3.0-val.
- **A csomagban mellékelt adatok**: IGRF-14 együtthatók (IAGA, a NOAA NCEI terjeszti szerzői jogi védelem alá nem eső kormányzati anyagként); JTDX `call3.txt` (hívójel → lokátor archívum, [21]-es forrás).
- **A program futása közben letöltött adatok** (nincsenek a csomagban): Natural Earth (közkincs); NOAA SWPC (amerikai kormányzati adatok, közkincs); GIRO ionoszondák (CC BY-NC-SA 4.0, kizárólag nem kereskedelmi felhasználásra); APRS-IS csak olvasásra, jelszó nélkül és csomagküldés nélkül; nyilvános DX cluster, RBN és PSKReporter spotok. A spotarchívum a felhasználó számítógépén marad.

## A projekt támogatása
Az E-LAYER ANALYZER ingyenes. Ha hasznosnak találod, meghívhatsz egy kávéra a **[Ko-fi](https://ko-fi.com/ic8tem)** oldalon.
