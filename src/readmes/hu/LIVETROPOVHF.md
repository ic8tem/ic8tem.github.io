<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Élő VHF/UHF troposzférikus terjedés rádióamatőröknek — IC8TEM-től**

A LIVETROPOVHF egyetlen térképen mutatja a tropo-előrejelzést és azt, ami 144 MHz-től felfelé valóban történik a sávokon.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Mit csinál
- **Előrejelzés** – Hepburn és F5LEN tropo-térképei világszerte összefésülve; izobárok, 850 hPa-os izotermák és hőmérsékleti inverzió (Open-Meteo).
- **Élő** – spotok DX clusterekből (ON0DXK, DXMAPS RBN skimmerrel, S50CLX), RBN-ből és DM4X-ből, PSKReporterből (MQTT), a saját WSJT-X / JTDX / MSHV dekódolásaid (UDP), RR73/73-ból kikövetkeztetett QSO-k.
- **Tiszta adatok** – csak 144 MHz és afelett (a GRAVES 143.050 megmarad); a meteor scatter, EME, QO-100 és a hamis hallgatók kiszűrve; az 1000 km feletti útvonalak a megerősítésig visszatartva.
- **Lokátorok** – mindig 6 karakteresek: CALL3.TXT, kézi bejegyzések, rétegzett fájlok, automatikus javítások DM4X-ből/RBN-ből, MMMonVHF frissítések és utolsó forrásként a G7VRD.
- **Saját előrejelzés (kísérleti, 1.2.0)** – a GFS függőleges profiljaiból számított nyereségtérkép (Bean & Dutton, Kerr), jelelőrejelzés két állomás között Copernicus GLO-30 terep felett (az 1.3.2 előtt SRTM1) (diffrakció, troposzórás, duktusok, ITU-R P.372 zaj), opcionális nyereség-kontúrok, izobárok és inverziós vonalak. Az 1.2.3-tól a Windows 7-es buildben is.
- **Fülek (öt csoport)** – Térkép; Előrejelzések (saját β, Hepburn, F5LEN); GRAVES; Adatok és források; Útmutatók. Régebbi lista: Térkép, Hepburn, F5LEN, Előrejelzés (kísérleti), GRAVES, Gyanús jelentések (önmagát tanító), Adatgyűjtés, három műszaki kézikönyv forrásokkal.
- **Hordozható** – minden a program mellett (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): nincs registry, nincs AppData. A felület 36 nyelvű.

## Letöltés
A legújabb verzió a **[Releases](../../releases/latest)** oldalon:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (a `C:\LIVETROPOVHF` mappába települ, rendszergazdai jogok nélkül) vagy a hordozható zip; x86 és ARM64 buildek is.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (vagy x86, vagy a hordozható zip): natív .NET Framework 4.8 build.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bites; **Alpine**.
- **Mac**: `.dmg` Apple Siliconhoz vagy Intelhez.

Fordítás forráskódból Windowson: kattints duplán a `build-win64.bat` fájlra (ha hiányzik, helyben telepíti a .NET 10 SDK-t).

## Windows 7 SP1 / 8.1
A szokásos Windows-build .NET 10-et használ, amely Windows 7-en nem indul el (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); az 1.0.1 .NET 6-os csomagjai sem indultak el minden Windows 7-en.
- Az **1.0.2**-től a **`-windows7-x64`** és **`-windows7-x86`** csomagok (telepítő vagy hordozható zip) egy külön, **.NET Framework 4.8**-ra írt program WinForms ablakkal (a forráskódban a `Win7` mappa). A motor, a térkép és a GRAVES nézet ugyanaz a kód, mint a szokásos buildben; az ablak és a rajzolás (GDI+) újra van írva. Ugyanazok a fülek, ugyanaz a 36 nyelv.
- **Microsoft .NET Framework 4.8** szükséges (a Windows 10/11 tartalmazza, Windows 7 SP1-re és 8.1-re ingyen letölthető): a telepítő ellenőrzi, és ha hiányzik, megnyitja a Microsoft letöltési oldalát.
- Windows 7-en hiányzik: a térképtengelyek OCR-olvasása és a kézi kalibrációs pad (a Hepburn és F5LEN régióknak gyári kiterjedésük van, így a gyakorlatban semmi sem változik).
- Ha Windows 7-re az 1.0.0-t vagy az 1.0.1-et telepítetted, töltsd le kézzel a `windows7` telepítőt, és telepítsd a régi fölé. A beállítások és az adatok megmaradnak; ettől kezdve a frissítések automatikusak. Részletek: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Automatikus frissítések
A program 30 percenként ellenőrzi a legújabb Release-t, és ha újabb, letölti a platformjához való hordozható csomagot, és csendben lecseréli a saját fájljait; az új verzió a következő indításkor indul el. A beállításokhoz, az archívumhoz, a `Dati\` mappához és a `CALL3.TXT`-hez soha nem nyúl.

## Dokumentáció
- [Wiki](../../wiki) – gyors kezdés, elvetési kritériumok, térképszínek.
- [CHANGELOG.md](CHANGELOG.md) – verziótörténet.
- A programban: *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* fülek (olaszul, Wordbe exportálhatók).

## Köszönetnyilvánítás
Tropo-térképek: W. R. Hepburn (DX Info Centre), F5LEN. Időjárás: NOAA GFS (NOMADS) és Open-Meteo; rádióklíma az ECMWF ERA5-ből az Open-Meteón keresztül (Copernicus Climate Change Service, CC BY 4.0). Terep: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 és © Airbus Defence and Space GmbH 2014–2018, az Európai Unió és az ESA által a COPERNICUS keretében biztosítva). Terjedési modellek: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Partvonalak: Natural Earth. Spotok: DX clusterek, Reverse Beacon Network, DM4X, PSKReporter. Hívójel-adatbázis: CALL3.TXT / MMMonVHF, G7VRD lokátor API. GRAVES adatok: PE1ITR és a YA-MS projekt.

Köszönet **I5MZY Massimo Zannoninak** a Windows 7-en és Windows 8-on végzett tesztekért.

## Licenc
A LIVETROPOVHF szabad szoftver a **GNU General Public License v3.0** alatt ([LICENSE](LICENSE)): használhatod, tanulmányozhatod, megoszthatod és módosíthatod; az általad terjesztett módosított változatoknak GPL-3.0 alatt kell maradniuk, a forráskódjukkal együtt. Garancia nélkül.

Harmadik féltől származó összetevők (mind GPL-3.0-kompatibilis): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite és System.Text.Json (MIT), SQLite (közkincs), ITM-port az NTIA/ITS kódjából (U.S. Government work). Az adatokat futás közben töltjük le a szolgáltatóiktól, és itt nem terjesztjük tovább (az ITU-R adatokra, a Copernicus DEM-re, a GFS-re, az ERA5-re, a térképekre és a spothálózatokra a saját feltételeik vonatkoznak).

---
*Rádióamatőr célú szoftver. Az előrejelzések iránymutatások, nem garanciák.*
