<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Live na tropospheric propagation sa VHF/UHF para sa mga radio amateur — gawa ni IC8TEM**

Pinagsasama ng LIVETROPOVHF sa iisang mapa ang tropo forecast at kung ano talaga ang nangyayari sa himpapawid mula 144 MHz pataas.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Ano ang ginagawa nito
- **Forecast** – mga tropo map ng Hepburn at F5LEN, pinagsama para sa buong mundo; mga isobar, isotherm sa 850 hPa at thermal inversion (Open-Meteo).
- **Live** – mga spot mula sa mga DX cluster (ON0DXK, DXMAPS na may RBN skimmer, S50CLX), RBN at DM4X, PSKReporter (MQTT), sarili ninyong mga decode ng WSJT-X / JTDX / MSHV (UDP), mga QSO na hinuha mula sa RR73/73.
- **Malinis na data** – 144 MHz pataas lamang (pinananatili ang GRAVES 143.050); sinasala ang meteor scatter, EME, QO-100 at mga pekeng tagapakinig; ang mga path na lampas 1000 km ay pinipigil hanggang makumpirma.
- **Mga locator** – laging 6 na character: CALL3.TXT, mga manu-manong entry, mga layered na file, awtomatikong pagwawasto mula sa DM4X/RBN, mga update ng MMMonVHF at G7VRD bilang huling source.
- **Sariling forecast (eksperimental, 1.2.0)** – gain map na kinakalkula mula sa mga vertical profile ng GFS (Bean & Dutton, Kerr), prediksyon ng signal sa pagitan ng dalawang istasyon sa terrain ng Copernicus GLO-30 (SRTM1 bago ang 1.3.2) (diffraction, troposcatter, duct, ITU-R P.372 noise), opsyonal na mga gain contour, isobar at linya ng inversion. Kasama rin sa Windows 7 build mula 1.2.3.
- **Mga tab (limang grupo)** – Mapa; Mga Forecast (sariling β, Hepburn, F5LEN); GRAVES; Data at mga source; Mga Gabay. Lumang listahan: Mapa, Hepburn, F5LEN, Forecast (eksperimental), GRAVES, Mga kahina-hinalang ulat (self-learning), Pagkolekta ng data, tatlong teknikal na manwal na may mga source.
- **Portable** – lahat ay katabi ng programa (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): walang registry, walang AppData. Interface sa 36 na wika.

## Download
Kunin ang pinakabagong bersyon mula sa **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (nag-i-install sa `C:\LIVETROPOVHF`, walang admin rights) o ang portable na zip; may x86 at ARM64 build din.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (o x86, o ang portable na zip): isang native na build para sa .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` para sa Apple Silicon o Intel.

Para mag-build mula sa source sa Windows: i-double-click ang `build-win64.bat` (ini-install nito nang lokal ang .NET 10 SDK kung wala pa).

## Windows 7 SP1 / 8.1
Ang karaniwang Windows build ay gumagamit ng .NET 10, na hindi tumatakbo sa Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); ang mga package na .NET 6 ng 1.0.1 ay hindi rin tumakbo sa lahat ng Windows 7.
- Mula **1.0.2**, ang mga package na **`-windows7-x64`** at **`-windows7-x86`** (setup o portable na zip) ay isang hiwalay na programang isinulat para sa **.NET Framework 4.8** na may WinForms na window (folder na `Win7` sa mga source). Ang engine, mapa at view ng GRAVES ay parehong code ng karaniwang build; ang window at ang pagguhit (GDI+) ay muling isinulat. Parehong mga tab, parehong 36 na wika.
- Kailangan nito ang **Microsoft .NET Framework 4.8** (kasama sa Windows 10/11, libreng download para sa Windows 7 SP1 at 8.1): sinusuri ito ng setup at binubuksan ang download page ng Microsoft kung wala pa.
- Wala sa Windows 7: OCR na pagbasa ng mga axis ng mapa at ang manu-manong calibration bench (ang mga rehiyon ng Hepburn at F5LEN ay may factory extent, kaya sa praktika walang nagbabago).
- Kung nag-install kayo ng 1.0.0 o 1.0.1 sa Windows 7, i-download nang manu-mano ang setup na `windows7` at i-install ito sa ibabaw ng luma. Pinananatili ang mga setting at data; mula noon ay awtomatiko na ang mga update. Mga detalye: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Mga awtomatikong update
Tuwing 30 minuto, sinusuri ng programa ang pinakabagong Release at, kung mas bago, dina-download ang portable na package para sa platform nito at tahimik na pinapalitan ang sarili nitong mga file; magsisimula ang bagong bersyon sa susunod na pagbukas. Hindi kailanman ginagalaw ang mga setting, archive, `Dati\` at `CALL3.TXT`.

## Dokumentasyon
- [Wiki](../../wiki) – mabilis na pagsisimula, pamantayan sa pagtatapon, mga kulay ng mapa.
- [CHANGELOG.md](CHANGELOG.md) – kasaysayan ng mga bersyon.
- Sa programa: mga tab na *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (Italyano, maaaring i-export sa Word).

## Mga kredito
Mga tropo map: W. R. Hepburn (DX Info Centre), F5LEN. Panahon: NOAA GFS (NOMADS) at Open-Meteo; radio climate mula sa ECMWF ERA5 sa pamamagitan ng Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terrain: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 at © Airbus Defence and Space GmbH 2014–2018, ibinigay sa ilalim ng COPERNICUS ng European Union at ESA). Mga modelo ng propagation: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Mga baybayin: Natural Earth. Mga spot: mga DX cluster, Reverse Beacon Network, DM4X, PSKReporter. Database ng callsign: CALL3.TXT / MMMonVHF, G7VRD locator API. Data ng GRAVES: PE1ITR at ang proyektong YA-MS.

Salamat kay **I5MZY Massimo Zannoni** sa pagsubok sa Windows 7 at Windows 8.

## Lisensya
Ang LIVETROPOVHF ay free software sa ilalim ng **GNU General Public License v3.0** ([LICENSE](LICENSE)): maaari ninyo itong gamitin, pag-aralan, ibahagi at baguhin; ang mga binagong bersyon na inyong ipinamamahagi ay dapat manatili sa ilalim ng GPL-3.0 kasama ang kanilang source code. Walang garantiya.

Mga third-party na bahagi (lahat ay compatible sa GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite at System.Text.Json (MIT), SQLite (public domain), ITM port mula sa code ng NTIA/ITS (U.S. Government work). Ang data ay dina-download habang tumatakbo mula sa kanilang mga provider at hindi muling ipinamamahagi rito (ang data ng ITU-R, Copernicus DEM, GFS, ERA5, mga mapa at mga spot network ay may sarili nilang mga termino).

---
*Software para sa gamit sa amateur radio. Ang mga forecast ay mga indikasyon, hindi garantiya.*
