<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Live troposferische propagatie op VHF/UHF voor zendamateurs — door IC8TEM**

LIVETROPOVHF brengt op één kaart de tropovoorspelling samen met wat er vanaf 144 MHz werkelijk in de lucht gebeurt.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Wat het doet
- **Voorspelling** – tropokaarten van Hepburn en F5LEN, wereldwijd samengevoegd; isobaren, 850 hPa-isothermen en temperatuurinversie (Open-Meteo).
- **Live** – spots van DX-clusters (ON0DXK, DXMAPS met RBN-skimmer, S50CLX), RBN en DM4X, PSKReporter (MQTT), uw eigen WSJT-X- / JTDX- / MSHV-decodes (UDP), QSO's afgeleid uit RR73/73.
- **Schone gegevens** – alleen 144 MHz en hoger (GRAVES 143.050 blijft); meteor scatter, EME, QO-100 en nep-luisteraars eruit gefilterd; paden boven 1000 km worden vastgehouden tot ze bevestigd zijn.
- **Locators** – altijd 6 tekens: CALL3.TXT, handmatige invoer, bestanden in lagen, automatische correcties uit DM4X/RBN, MMMonVHF-updates en G7VRD als laatste bron.
- **Eigen voorspelling (experimenteel, 1.2.0)** – gainkaart berekend uit verticale GFS-profielen (Bean & Dutton, Kerr), signaalvoorspelling tussen twee stations over Copernicus GLO-30-terrein (SRTM1 vóór 1.3.2) (diffractie, troposcatter, ducts, ITU-R P.372-ruis), optionele gaincontouren, isobaren en inversielijnen. Vanaf 1.2.3 ook in de Windows 7-build.
- **Tabbladen (vijf groepen)** – Kaart; Voorspellingen (eigen β, Hepburn, F5LEN); GRAVES; Gegevens & bronnen; Handleidingen. Oudere lijst: Kaart, Hepburn, F5LEN, Voorspelling (experimenteel), GRAVES, Verdachte meldingen (zelflerend), Gegevensverzameling, drie technische handleidingen met bronnen.
- **Draagbaar** – alles naast het programma (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): geen register, geen AppData. Interface in 36 talen.

## Download
Haal de nieuwste versie op bij **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (installeert in `C:\LIVETROPOVHF`, zonder beheerdersrechten) of de draagbare zip; ook x86- en ARM64-builds.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (of x86, of de draagbare zip): een native build voor .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` voor Apple Silicon of Intel.

Compileren vanuit de broncode op Windows: dubbelklik op `build-win64.bat` (installeert de .NET 10 SDK lokaal als die ontbreekt).

## Windows 7 SP1 / 8.1
De standaard Windows-build gebruikt .NET 10, dat niet start op Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); de .NET 6-pakketten van 1.0.1 startten ook niet op elke Windows 7.
- Vanaf **1.0.2** zijn de pakketten **`-windows7-x64`** en **`-windows7-x86`** (setup of draagbare zip) een apart programma, geschreven voor **.NET Framework 4.8** met een WinForms-venster (map `Win7` in de broncode). Rekenkern, kaart en GRAVES-weergave zijn dezelfde code als de standaardbuild; het venster en het tekenen (GDI+) zijn herschreven. Dezelfde tabbladen, dezelfde 36 talen.
- Het vereist **Microsoft .NET Framework 4.8** (inbegrepen in Windows 10/11, gratis te downloaden voor Windows 7 SP1 en 8.1): de setup controleert dit en opent de downloadpagina van Microsoft als het ontbreekt.
- Ontbreekt op Windows 7: OCR-lezing van de kaartassen en de handmatige kalibratiebank (de regio's van Hepburn en F5LEN hebben fabrieksgrenzen, dus in de praktijk verandert er niets).
- Als u 1.0.0 of 1.0.1 op Windows 7 hebt geïnstalleerd, download dan de `windows7`-setup handmatig en installeer die over de oude heen. Instellingen en gegevens blijven behouden; daarna gaan de updates automatisch. Details: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Automatische updates
Elke 30 minuten controleert het programma de nieuwste Release en, als die nieuwer is, downloadt het het draagbare pakket voor zijn platform en vervangt het stil zijn eigen bestanden; de nieuwe versie start bij de volgende keer opstarten. Instellingen, archief, `Dati\` en `CALL3.TXT` worden nooit aangeraakt.

## Documentatie
- [Wiki](../../wiki) – snelstart, afwijzingscriteria, kaartkleuren.
- [CHANGELOG.md](CHANGELOG.md) – versiegeschiedenis.
- In het programma: tabbladen *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (Italiaans, exporteerbaar naar Word).

## Dankbetuigingen
Tropokaarten: W. R. Hepburn (DX Info Centre), F5LEN. Weer: NOAA GFS (NOMADS) en Open-Meteo; radioklimaat uit ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terrein: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 en © Airbus Defence and Space GmbH 2014–2018, geleverd onder COPERNICUS door de Europese Unie en ESA). Propagatiemodellen: NTIA/ITS Irregular Terrain Model (werk van de Amerikaanse overheid), ITU-R P.452, P.617, P.453, NBS TN101. Kustlijnen: Natural Earth. Spots: DX-clusters, Reverse Beacon Network, DM4X, PSKReporter. Roepnamendatabase: CALL3.TXT / MMMonVHF, G7VRD-locator-API. GRAVES-gegevens: PE1ITR en het YA-MS-project.

Dank aan **I5MZY Massimo Zannoni** voor het testen op Windows 7 en Windows 8.

## Licentie
LIVETROPOVHF is vrije software onder de **GNU General Public License v3.0** ([LICENSE](LICENSE)): u mag het gebruiken, bestuderen, delen en wijzigen; gewijzigde versies die u verspreidt, moeten onder GPL-3.0 blijven, met hun broncode. Geen garantie.

Componenten van derden (alle compatibel met GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite en System.Text.Json (MIT), SQLite (publiek domein), ITM-port van NTIA/ITS-code (werk van de Amerikaanse overheid). Gegevens worden tijdens het draaien bij hun leveranciers gedownload en worden hier niet herverspreid (ITU-R-gegevens, Copernicus DEM, GFS, ERA5, kaarten en spotnetwerken behouden hun eigen voorwaarden).

---
*Software voor amateurradiogebruik. Voorspellingen zijn aanwijzingen, geen garanties.*
