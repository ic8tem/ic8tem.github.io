<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Troposfærisk VHF/UHF-utbredelse i sanntid for radioamatører — av IC8TEM**

LIVETROPOVHF samler på ett kart tropoprognosen og det som faktisk skjer på lufta fra 144 MHz og oppover.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Hva det gjør
- **Prognose** – tropokart fra Hepburn og F5LEN, slått sammen for hele verden; isobarer, 850 hPa-isotermer og temperaturinversjon (Open-Meteo).
- **Sanntid** – spotter fra DX-cluster (ON0DXK, DXMAPS med RBN-skimmer, S50CLX), RBN og DM4X, PSKReporter (MQTT), dine egne WSJT-X- / JTDX- / MSHV-dekodinger (UDP), QSO-er utledet fra RR73/73.
- **Rene data** – bare 144 MHz og oppover (GRAVES 143.050 beholdes); meteor scatter, EME, QO-100 og falske lyttere filtreres bort; forbindelser over 1000 km holdes tilbake til de er bekreftet.
- **Lokatorer** – alltid 6 tegn: CALL3.TXT, manuelle oppføringer, lagdelte filer, automatiske korreksjoner fra DM4X/RBN, MMMonVHF-oppdateringer og G7VRD som siste kilde.
- **Egen prognose (eksperimentell, 1.2.0)** – forsterkningskart beregnet fra vertikalprofiler fra GFS (Bean & Dutton, Kerr), signalprediksjon mellom to stasjoner over Copernicus GLO-30-terreng (SRTM1 før 1.3.2) (diffraksjon, troposcatter, ducting, ITU-R P.372-støy), valgfrie forsterkningskonturer, isobarer og inversjonslinjer. Også i Windows 7-bygget fra 1.2.3.
- **Faner (fem grupper)** – Kart; Prognoser (egen β, Hepburn, F5LEN); GRAVES; Data og kilder; Veiledninger. Eldre liste: Kart, Hepburn, F5LEN, Prognose (eksperimentell), GRAVES, Mistenkelige rapporter (selvlærende), Datainnsamling, tre tekniske manualer med kilder.
- **Portabel** – alt ved siden av programmet (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): ikke noe register, ingen AppData. Grensesnitt på 36 språk.

## Nedlasting
Hent siste versjon fra **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (installeres i `C:\LIVETROPOVHF`, uten administratorrettigheter) eller den portable zip-filen; også x86- og ARM64-bygg.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (eller x86, eller den portable zip-filen): et eget bygg for .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` for Apple Silicon eller Intel.

For å bygge fra kildekode på Windows: dobbeltklikk på `build-win64.bat` (den installerer .NET 10 SDK lokalt hvis den mangler).

## Windows 7 SP1 / 8.1
Standardbygget for Windows bruker .NET 10, som ikke starter på Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); .NET 6-pakkene i 1.0.1 startet heller ikke på alle Windows 7-maskiner.
- Fra **1.0.2** er pakkene **`-windows7-x64`** og **`-windows7-x86`** (installasjon eller portabel zip) et eget program skrevet for **.NET Framework 4.8** med et WinForms-vindu (mappen `Win7` i kildekoden). Motor, kart og GRAVES-visning er samme kode som standardbygget; vinduet og tegningen (GDI+) er skrevet på nytt. Samme faner, samme 36 språk.
- Det krever **Microsoft .NET Framework 4.8** (inkludert i Windows 10/11, gratis nedlasting for Windows 7 SP1 og 8.1): installasjonen sjekker og åpner Microsofts nedlastingsside hvis det mangler.
- Mangler på Windows 7: OCR-lesing av kartaksene og den manuelle kalibreringsbenken (Hepburn- og F5LEN-områdene har fabrikkinnstilte utstrekninger, så i praksis endres ingenting).
- Har du installert 1.0.0 eller 1.0.1 på Windows 7, last ned `windows7`-installasjonen manuelt og installer den over den gamle. Innstillinger og data beholdes; deretter er oppdateringene automatiske. Detaljer: [Wiki – Windows 7 og 8.1](../../wiki/Windows-7-e-8.1).

## Automatiske oppdateringer
Hvert 30. minutt sjekker programmet siste Release og, hvis den er nyere, laster ned den portable pakken for sin plattform og erstatter sine egne filer i stillhet; den nye versjonen starter ved neste oppstart. Innstillinger, arkiv, `Dati\` og `CALL3.TXT` røres aldri.

## Dokumentasjon
- [Wiki](../../wiki) – hurtigstart, forkastingskriterier, kartfarger.
- [CHANGELOG.md](CHANGELOG.md) – versjonshistorikk.
- I programmet: fanene *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (italiensk, kan eksporteres til Word).

## Takk
Tropokart: W. R. Hepburn (DX Info Centre), F5LEN. Vær: NOAA GFS (NOMADS) og Open-Meteo; radioklima fra ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terreng: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 og © Airbus Defence and Space GmbH 2014–2018, levert under COPERNICUS av Den europeiske union og ESA). Utbredelsesmodeller: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Kystlinjer: Natural Earth. Spotter: DX-cluster, Reverse Beacon Network, DM4X, PSKReporter. Kallesignaldatabase: CALL3.TXT / MMMonVHF, G7VRD lokator-API. GRAVES-data: PE1ITR og prosjektet YA-MS.

Takk til **I5MZY Massimo Zannoni** for testing på Windows 7 og Windows 8.

## Lisens
LIVETROPOVHF er fri programvare under **GNU General Public License v3.0** ([LICENSE](LICENSE)): du kan bruke, studere, dele og endre den; endrede versjoner du distribuerer må forbli under GPL-3.0 med kildekoden. Ingen garanti.

Tredjepartskomponenter (alle kompatible med GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite og System.Text.Json (MIT), SQLite (public domain), ITM-port fra NTIA/ITS-kode (U.S. Government work). Data lastes ned under kjøring fra leverandørene sine og videredistribueres ikke her (ITU-R-data, Copernicus DEM, GFS, ERA5, kart og spotnettverk beholder sine egne vilkår).

---
*Programvare for amatørradiobruk. Prognoser er indikasjoner, ikke garantier.*
