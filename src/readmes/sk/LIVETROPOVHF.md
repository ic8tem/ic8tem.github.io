<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Troposférické šírenie VKV/UKV naživo pre rádioamatérov — od IC8TEM**

LIVETROPOVHF zobrazuje na jednej mape predpoveď troposférického šírenia aj to, čo sa skutočne deje na pásmach od 144 MHz vyššie.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Čo robí
- **Predpoveď** – tropo mapy Hepburn a F5LEN, zlúčené pre celý svet; izobary, izotermy v 850 hPa a teplotná inverzia (Open-Meteo).
- **Naživo** – spoty z DX clusterov (ON0DXK, DXMAPS s RBN skimrom, S50CLX), RBN a DM4X, PSKReporter (MQTT), vaše vlastné dekódovania WSJT-X / JTDX / MSHV (UDP), QSO odvodené z RR73/73.
- **Čisté údaje** – iba 144 MHz a vyššie (GRAVES 143.050 sa ponecháva); meteor scatter, EME, QO-100 a falošní poslucháči sú odfiltrovaní; trasy nad 1000 km sa zadržia, kým nie sú potvrdené.
- **Lokátory** – vždy 6 znakov: CALL3.TXT, ručné záznamy, vrstvené súbory, automatické opravy z DM4X/RBN, aktualizácie MMMonVHF a G7VRD ako posledný zdroj.
- **Vlastná predpoveď (experimentálna, 1.2.0)** – mapa zisku vypočítaná z vertikálnych profilov GFS (Bean & Dutton, Kerr), predpoveď signálu medzi dvoma stanicami nad terénom Copernicus GLO-30 (pred 1.3.2 SRTM1) (difrakcia, troposcatter, dukty, šum ITU-R P.372), voliteľné obrysy zisku, izobary a čiary inverzie. Od 1.2.3 aj v zostavení pre Windows 7.
- **Karty (päť skupín)** – Mapa; Predpovede (vlastná β, Hepburn, F5LEN); GRAVES; Údaje a zdroje; Návody. Starší zoznam: Mapa, Hepburn, F5LEN, Predpoveď (experimentálna), GRAVES, Podozrivé hlásenia (samoučiace sa), Zber údajov, tri technické príručky so zdrojmi.
- **Prenosný** – všetko vedľa programu (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): žiadny register, žiadne AppData. Rozhranie v 36 jazykoch.

## Stiahnutie
Najnovšiu verziu nájdete na stránke **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (inštaluje do `C:\LIVETROPOVHF`, bez práv správcu) alebo prenosný zip; aj zostavenia x86 a ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (alebo x86, alebo prenosný zip): natívne zostavenie pre .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` pre Apple Silicon alebo Intel.

Zostavenie zo zdrojového kódu vo Windows: dvakrát kliknite na `build-win64.bat` (ak chýba .NET 10 SDK, nainštaluje ho lokálne).

## Windows 7 SP1 / 8.1
Štandardné zostavenie pre Windows používa .NET 10, ktorý sa na Windows 7 nespustí (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); ani balíky .NET 6 verzie 1.0.1 sa nespustili na každom Windows 7.
- Od verzie **1.0.2** sú balíky **`-windows7-x64`** a **`-windows7-x86`** (inštalátor alebo prenosný zip) samostatný program napísaný pre **.NET Framework 4.8** s oknom WinForms (priečinok `Win7` v zdrojových kódoch). Jadro, mapa a zobrazenie GRAVES sú rovnaký kód ako v štandardnom zostavení; okno a vykresľovanie (GDI+) sú prepísané. Rovnaké karty, rovnakých 36 jazykov.
- Vyžaduje **Microsoft .NET Framework 4.8** (súčasť Windows 10/11, bezplatné stiahnutie pre Windows 7 SP1 a 8.1): inštalátor to skontroluje a ak chýba, otvorí stránku Microsoftu na stiahnutie.
- Na Windows 7 chýba: OCR čítanie osí mapy a ručné kalibračné prostredie (oblasti Hepburn a F5LEN majú výrobné rozsahy, takže v praxi sa nič nemení).
- Ak ste na Windows 7 nainštalovali 1.0.0 alebo 1.0.1, stiahnite ručne inštalátor `windows7` a nainštalujte ho cez starú verziu. Nastavenia a údaje sa zachovajú; odvtedy sú aktualizácie automatické. Podrobnosti: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Automatické aktualizácie
Každých 30 minút program kontroluje najnovšie vydanie (Release) a ak je novšie, stiahne prenosný balík pre svoju platformu a ticho nahradí vlastné súbory; nová verzia sa spustí pri ďalšom spustení. Nastavení, archívu, `Dati\` a `CALL3.TXT` sa nikdy nedotkne.

## Dokumentácia
- [Wiki](../../wiki) – rýchly štart, kritériá vyraďovania, farby mapy.
- [CHANGELOG.md](CHANGELOG.md) – história verzií.
- V programe: karty *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (po taliansky, exportovateľné do Wordu).

## Poďakovanie
Tropo mapy: W. R. Hepburn (DX Info Centre), F5LEN. Počasie: NOAA GFS (NOMADS) a Open-Meteo; rádiová klíma z ECMWF ERA5 cez Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terén: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 a © Airbus Defence and Space GmbH 2014–2018, poskytnuté v rámci COPERNICUS Európskou úniou a ESA). Modely šírenia: NTIA/ITS Irregular Terrain Model (dielo vlády USA), ITU-R P.452, P.617, P.453, NBS TN101. Pobrežia: Natural Earth. Spoty: DX clustery, Reverse Beacon Network, DM4X, PSKReporter. Databáza značiek: CALL3.TXT / MMMonVHF, API lokátorov G7VRD. Údaje GRAVES: PE1ITR a projekt YA-MS.

Ďakujem **I5MZY Massimovi Zannonimu** za testovanie na Windows 7 a Windows 8.

## Licencia
LIVETROPOVHF je slobodný softvér pod licenciou **GNU General Public License v3.0** ([LICENSE](LICENSE)): môžete ho používať, študovať, zdieľať a upravovať; upravené verzie, ktoré šírite, musia zostať pod GPL-3.0 aj so zdrojovým kódom. Bez záruky.

Komponenty tretích strán (všetky kompatibilné s GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite a System.Text.Json (MIT), SQLite (public domain), port ITM z kódu NTIA/ITS (dielo vlády USA). Údaje sa sťahujú za behu od ich poskytovateľov a nie sú tu ďalej šírené (údaje ITU-R, Copernicus DEM, GFS, ERA5, mapy a siete spotov majú vlastné podmienky).

---
*Softvér na rádioamatérske použitie. Predpovede sú orientačné, nie zaručené.*
