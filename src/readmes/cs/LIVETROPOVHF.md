<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Troposférické šíření na VKV/UKV živě pro radioamatéry — od IC8TEM**

LIVETROPOVHF spojuje na jedné mapě předpověď troposférického šíření a to, co se skutečně děje na pásmech od 144 MHz výše.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Co umí
- **Předpověď** – tropo mapy Hepburn a F5LEN, sloučené pro celý svět; izobary, izotermy 850 hPa a teplotní inverze (Open-Meteo).
- **Živě** – spoty z DX clusterů (ON0DXK, DXMAPS se skimmerem RBN, S50CLX), RBN a DM4X, PSKReporter (MQTT), vaše vlastní dekódy z WSJT-X / JTDX / MSHV (UDP), spojení odvozená z RR73/73.
- **Čistá data** – jen 144 MHz a výše (GRAVES 143.050 ponechán); meteor scatter, EME, QO-100 a falešní posluchači odfiltrováni; trasy nad 1000 km pozdrženy až do potvrzení.
- **Lokátory** – vždy 6 znaků: CALL3.TXT, ruční záznamy, vrstvené soubory, automatické opravy z DM4X/RBN, aktualizace MMMonVHF a G7VRD jako poslední zdroj.
- **Vlastní předpověď (experimentální, 1.2.0)** – mapa zisku vypočtená z vertikálních profilů GFS (Bean & Dutton, Kerr), předpověď signálu mezi dvěma stanicemi nad terénem Copernicus GLO-30 (před 1.3.2 SRTM1) (difrakce, troposcatter, dukty, šum ITU-R P.372), volitelné vrstevnice zisku, izobary a inverzní čáry. Od 1.2.3 i v sestavení pro Windows 7.
- **Záložky (pět skupin)** – Mapa; Předpovědi (vlastní β, Hepburn, F5LEN); GRAVES; Data a zdroje; Návody. Starší seznam: Mapa, Hepburn, F5LEN, Předpověď (experimentální), GRAVES, Podezřelá hlášení (samoučící), Sběr dat, tři technické příručky se zdroji.
- **Přenosný** – vše vedle programu (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): žádný registr, žádné AppData. Rozhraní v 36 jazycích.

## Stažení
Nejnovější verzi získáte na stránce **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (instaluje do `C:\LIVETROPOVHF`, bez práv správce) nebo přenosný zip; k dispozici i sestavení x86 a ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (nebo x86, nebo přenosný zip): nativní sestavení pro .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` pro Apple Silicon nebo Intel.

Sestavení ze zdrojového kódu ve Windows: dvakrát klikněte na `build-win64.bat` (pokud chybí, lokálně nainstaluje .NET 10 SDK).

## Windows 7 SP1 / 8.1
Standardní sestavení pro Windows používá .NET 10, které se ve Windows 7 nespustí (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); balíčky .NET 6 verze 1.0.1 se také nespouštěly na všech Windows 7.
- Od **1.0.2** jsou balíčky **`-windows7-x64`** a **`-windows7-x86`** (instalátor nebo přenosný zip) samostatným programem napsaným pro **.NET Framework 4.8** s oknem WinForms (složka `Win7` ve zdrojích). Jádro, mapa a zobrazení GRAVES jsou stejný kód jako ve standardním sestavení; okno a kreslení (GDI+) jsou přepsány. Stejné záložky, stejných 36 jazyků.
- Vyžaduje **Microsoft .NET Framework 4.8** (součástí Windows 10/11, zdarma ke stažení pro Windows 7 SP1 a 8.1): instalátor to zkontroluje, a pokud chybí, otevře stránku Microsoftu ke stažení.
- Ve Windows 7 chybí: OCR čtení os mapy a ruční kalibrační stůl (oblasti Hepburn a F5LEN mají výchozí rozsahy z výroby, takže se v praxi nic nemění).
- Pokud jste ve Windows 7 nainstalovali 1.0.0 nebo 1.0.1, stáhněte ručně instalátor `windows7` a nainstalujte jej přes starou verzi. Nastavení a data se zachovají; od té doby jsou aktualizace automatické. Podrobnosti: [Wiki – Windows 7 a 8.1](../../wiki/Windows-7-e-8.1).

## Automatické aktualizace
Každých 30 minut program kontroluje nejnovější Release a, je-li novější, stáhne přenosný balíček pro svou platformu a tiše nahradí své vlastní soubory; nová verze se spustí při příštím spuštění. Nastavení, archiv, `Dati\` a `CALL3.TXT` zůstávají vždy nedotčeny.

## Dokumentace
- [Wiki](../../wiki) – rychlý start, kritéria vyřazení, barvy mapy.
- [CHANGELOG.md](CHANGELOG.md) – historie verzí.
- V programu: záložky *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (italsky, exportovatelné do Wordu).

## Poděkování
Tropo mapy: W. R. Hepburn (DX Info Centre), F5LEN. Počasí: NOAA GFS (NOMADS) a Open-Meteo; radioklima z ECMWF ERA5 přes Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terén: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 a © Airbus Defence and Space GmbH 2014–2018, poskytnuto v rámci programu COPERNICUS Evropskou unií a ESA). Modely šíření: NTIA/ITS Irregular Terrain Model (dílo vlády USA), ITU-R P.452, P.617, P.453, NBS TN101. Pobřeží: Natural Earth. Spoty: DX clustery, Reverse Beacon Network, DM4X, PSKReporter. Databáze značek: CALL3.TXT / MMMonVHF, API lokátorů G7VRD. Data GRAVES: PE1ITR a projekt YA-MS.

Děkuji **I5MZY Massimo Zannoni** za testování ve Windows 7 a Windows 8.

## Licence
LIVETROPOVHF je svobodný software pod licencí **GNU General Public License v3.0** ([LICENSE](LICENSE)): smíte jej používat, studovat, sdílet a upravovat; upravené verze, které šíříte, musí zůstat pod GPL-3.0 i se zdrojovým kódem. Bez záruky.

Komponenty třetích stran (všechny kompatibilní s GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite a System.Text.Json (MIT), SQLite (volné dílo), port ITM z kódu NTIA/ITS (dílo vlády USA). Data se stahují za běhu od jejich poskytovatelů a nejsou zde dále šířena (data ITU-R, Copernicus DEM, GFS, ERA5, mapy a sítě spotů mají své vlastní podmínky).

---
*Software pro radioamatérské použití. Předpovědi jsou orientační, nikoli záruky.*
