<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

A **YA-MS** élőben és előrejelzésként kiszámítja a meteorrajok hatékonyságát a rádióamatőr **meteor scatter** összeköttetésekhez (50–432 MHz): hol vannak a radiánsok, mely hot spotokat érdemes használni, mikor működik legjobban az útvonal, és mekkora jel érkezik.
Készítette: Costantino Cerrotta IC8TEM. Ingyenes, Windowsra, Linuxra, Raspberry Pi-re és Macre. A felület 37 nyelvű (a szlovák 2026.11.27-én került be), a wiki és a kézikönyvek 36 nyelvűek.

![Előrejelzés-számítás: égbolt-nézet, útvonaltérkép és hot spotok](docs/screenshots/readme/en-1.png)

## Mit csinál
- **Előrejelzés-számítás**: égbolt-nézet a radiánsokkal, útvonaltérkép Hot A / Hot B pontokkal, antennalebeny, PREV zónák és legjobb irányok; összesítő sáv a választott időpont hatékonyságával (dátum és órák −12-től +36 óráig).
- **Hatékonyság-számítás** óráról órára minden rajra, összevetve a DH9GCD-képlettel, a kész *Óvatos* (alapértelmezett) és *DJ5HG szerint* beállításokkal.
- **Geometria és útcsillapítás**: útcsillapítás (McKinley, ITU-R P.843) és link budget óvatos értékekkel.
- **Élő adatok**: a SKiYMET meteorradarok (Collm, Sodankylä) fluxusa 50/144/432 MHz-re vonatkozó becsléssel, a GRAVES radar, MS spotok gyűjtése DX clusterből, a Reverse Beacon Networkből és a PSKReporterből (MQTT-n is), élő forgalom térképen.
- **Műszaki dokumentumok**: források összehasonlításokkal, számítási kézikönyv és a hatékonyság magyarázata az összes egyenlettel.

![Óránkénti hatékonyság-számítás](docs/screenshots/readme/en-2.png)

![Meteorradar-fluxus](docs/screenshots/readme/en-3.png)

## Telepítés
A **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** oldalról:
- **Windows**: `...-windows-x64-setup.exe` (32 bites: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) vagy a hordozható zip;
- **Linux**: `ya-ms_..._amd64.deb` vagy `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` vagy `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; frissítés az új csomag telepítésével);
- **FreeBSD amd64** (kísérleti, nem tesztelt): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (lásd `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` vagy a 64 és 32 bites tar.gz;
- **Linux ARM** (pl. Slackware ARM64, armv7l lapok): `...-linux-arm64.tar.gz` vagy `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` vagy `...-mac-intel.dmg` (vagy az app.zip). Ha a macOS blokkolja az első indítást: Rendszerbeállítások > Adatvédelem és biztonság > **Megnyitás mégis**. macOS 11-13 esetén: a `...-mac-legacy-...` csomagok (.NET 8).
- **Mac Homebrew-val**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (az Applications/YA-MS mappába települ);

Az adatok a program melletti `data` mappában maradnak. Teljes útmutató a **[wikiben](https://github.com/ic8tem/YA-MS/wiki)** és a `LEGGIMI.txt` fájlban.

Az 1.8.0-tól a YA-MS magától ellenőrzi a GitHubon, van-e új verzió, és egy kattintással frissül (**Frissítések** gomb alul), megtartva a `data` mappát; ha programfájlok hiányoznak, felajánlja azok újbóli letöltését.

## Fő forrás
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: hogyan érjük el egész Európát VHF-en egész évben, különösebb eszközök nélkül). A többi forrás a programban és a wikiben szerepel.

## Fordítás
A telepítőket a GitHub Actions készíti (`.github/workflows/build.yml`) a `release` ág minden frissítésekor (a verzió a `VERSION` fájlból). Helyben: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Az összes nyelvű dokumentumot a `tools/build_documenti.sh` állítja elő újra.

A radaradatok a tulajdonosaikéi (Lipcsei Egyetem / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licenc
A YA-MS bármilyen nem kereskedelmi felhasználásra ingyenes (személyes, rádióamatőr, tanulási és kutatási célra, iskolák, egyesületek és közintézmények számára is) a PolyForm Noncommercial License 1.0.0 alapján ([LICENSE.md](LICENSE.md) fájl; az angol szöveg a mérvadó). Kereskedelmi felhasználás a szerző engedélye nélkül nem megengedett. Mindenféle garancia nélkül terjesztjük. Az 1.8.27-ig terjedő verziók a GNU GPL-3.0 alatt maradnak. Közlemény és harmadik féltől származó részek: [NOTICE.md](NOTICE.md).

## A projekt támogatása
A YA-MS ingyenes. Ha hasznosnak találod, meghívhatsz egy kávéra a **[Ko-fi](https://ko-fi.com/ic8tem)** oldalon.
