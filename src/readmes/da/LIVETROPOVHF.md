<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Troposfærisk VHF/UHF-udbredelse i realtid for radioamatører — af IC8TEM**

LIVETROPOVHF samler på ét kort tropo-prognosen og det, der faktisk sker i æteren fra 144 MHz og op.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Hvad det gør
- **Prognose** – tropokort fra Hepburn og F5LEN, flettet til hele verden; isobarer, 850 hPa-isotermer og temperaturinversion (Open-Meteo).
- **Live** – spots fra DX clusters (ON0DXK, DXMAPS med RBN skimmer, S50CLX), RBN og DM4X, PSKReporter (MQTT), dine egne WSJT-X / JTDX / MSHV-dekodninger (UDP), QSO'er udledt af RR73/73.
- **Rene data** – kun 144 MHz og op (GRAVES 143.050 bevares); meteor scatter, EME, QO-100 og falske lyttere filtreres fra; forbindelser over 1000 km holdes tilbage, indtil de er bekræftet.
- **Locatorer** – altid 6 tegn: CALL3.TXT, manuelle indtastninger, lagdelte filer, automatiske rettelser fra DM4X/RBN, MMMonVHF-opdateringer og G7VRD som sidste kilde.
- **Egen prognose (eksperimentel, 1.2.0)** – forstærkningskort beregnet ud fra GFS' vertikale profiler (Bean & Dutton, Kerr), signalforudsigelse mellem to stationer over Copernicus GLO-30-terræn (SRTM1 før 1.3.2) (diffraktion, troposcatter, ducts, ITU-R P.372-støj), valgfrie forstærkningskonturer, isobarer og inversionslinjer. Også i Windows 7-versionen fra 1.2.3.
- **Faner (fem grupper)** – Kort; Prognoser (egen β, Hepburn, F5LEN); GRAVES; Data og kilder; Vejledninger. Tidligere liste: Kort, Hepburn, F5LEN, Prognose (eksperimentel), GRAVES, Mistænkelige rapporter (selvlærende), Dataindsamling, tre tekniske manualer med kilder.
- **Portabel** – alt ved siden af programmet (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): ingen registreringsdatabase, ingen AppData. Brugerflade på 36 sprog.

## Download
Hent den seneste version fra **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (installerer i `C:\LIVETROPOVHF`, uden administratorrettigheder) eller den portable zip; også x86- og ARM64-versioner.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (eller x86, eller den portable zip): en native .NET Framework 4.8-version.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` til Apple Silicon eller Intel.

For at kompilere fra kildekode på Windows: dobbeltklik på `build-win64.bat` (den installerer .NET 10 SDK lokalt, hvis den mangler).

## Windows 7 SP1 / 8.1
Standardversionen til Windows bruger .NET 10, som ikke starter på Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); .NET 6-pakkerne i 1.0.1 startede heller ikke på alle Windows 7.
- Fra **1.0.2** er pakkerne **`-windows7-x64`** og **`-windows7-x86`** (setup eller portabel zip) et separat program skrevet til **.NET Framework 4.8** med et WinForms-vindue (mappen `Win7` i kildekoden). Motor, kort og GRAVES-visning er samme kode som standardversionen; vinduet og tegningen (GDI+) er omskrevet. Samme faner, samme 36 sprog.
- Det kræver **Microsoft .NET Framework 4.8** (inkluderet i Windows 10/11, gratis download til Windows 7 SP1 og 8.1): installationen kontrollerer det og åbner Microsofts downloadside, hvis det mangler.
- Mangler på Windows 7: OCR-aflæsning af kortenes akser og den manuelle kalibreringsbænk (Hepburn- og F5LEN-områderne har fabriksindstillede udstrækninger, så i praksis ændres intet).
- Hvis du har installeret 1.0.0 eller 1.0.1 på Windows 7, så download `windows7`-installationen manuelt og installér den oven på den gamle. Indstillinger og data bevares; derefter er opdateringerne automatiske. Detaljer: [Wiki – Windows 7 og 8.1](../../wiki/Windows-7-e-8.1).

## Automatiske opdateringer
Hvert 30. minut kontrollerer programmet den seneste Release og, hvis den er nyere, downloader den portable pakke til sin platform og erstatter lydløst sine egne filer; den nye version starter ved næste opstart. Indstillinger, arkiv, `Dati\` og `CALL3.TXT` røres aldrig.

## Dokumentation
- [Wiki](../../wiki) – hurtig start, frasorteringskriterier, kortfarver.
- [CHANGELOG.md](CHANGELOG.md) – versionshistorik.
- I programmet: fanerne *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (på italiensk, kan eksporteres til Word).

## Tak
Tropokort: W. R. Hepburn (DX Info Centre), F5LEN. Vejr: NOAA GFS (NOMADS) og Open-Meteo; radioklima fra ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terræn: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 og © Airbus Defence and Space GmbH 2014–2018, leveret under COPERNICUS af Den Europæiske Union og ESA). Udbredelsesmodeller: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Kystlinjer: Natural Earth. Spots: DX clusters, Reverse Beacon Network, DM4X, PSKReporter. Kaldesignaldatabase: CALL3.TXT / MMMonVHF, G7VRD locator API. GRAVES-data: PE1ITR og projektet YA-MS.

Tak til **I5MZY Massimo Zannoni** for test på Windows 7 og Windows 8.

## Licens
LIVETROPOVHF er fri software under **GNU General Public License v3.0** ([LICENSE](LICENSE)): du må bruge, studere, dele og ændre det; ændrede versioner, som du distribuerer, skal forblive under GPL-3.0 med deres kildekode. Ingen garanti.

Tredjepartskomponenter (alle kompatible med GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite og System.Text.Json (MIT), SQLite (public domain), ITM-port fra NTIA/ITS-kode (U.S. Government work). Data downloades under kørslen fra deres udbydere og videredistribueres ikke her (ITU-R-data, Copernicus DEM, GFS, ERA5, kort og spotnetværk har deres egne vilkår).

---
*Software til radioamatørbrug. Prognoser er vejledende, ikke garantier.*
